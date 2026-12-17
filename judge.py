"""
Evaluación de calidad de respuestas con LLM-as-judge.

Lee `phase3_results.csv` y, para cada turno con respuesta válida, llama a
un modelo juez (`deepseek-ai/DeepSeek-V4-Pro`) con:
  - el texto completo del PDF de la agencia (ground truth),
  - el historial de la sesión hasta el turno anterior,
  - la respuesta a evaluar.

El juez puntúa 3 dimensiones (1-5): coherencia, relevancia y fidelidad.
Guarda incremental en `judge_results.csv` (con resume) y genera
`judge_results.md` con promedios por modelo.

Ejecutar con:

    python judge.py

Requisitos: `pip install -r requirements.txt` y definir
`DEEPINFRA_API_KEY` en `.env`.
"""

import csv
import json
import os
import sys
import time

import requests

from evaluate_phase3 import PDF_PATH, load_pdf_text
from test_models import API_KEY, CHAT_URL, describe_error


JUDGE_MODEL = "deepseek-ai/DeepSeek-V4-Pro"

PHASE3_CSV = os.getenv("PHASE3_CSV_FILE", "phase3_results.csv")
OUT_CSV = os.getenv("JUDGE_CSV_FILE", "judge_results.csv")
OUT_MD = os.getenv("JUDGE_MD_FILE", "judge_results.md")

SLEEP_SECONDS = float(os.getenv("SLEEP_SECONDS", "0.2"))
MAX_TOKENS = 400
TEMPERATURE = 0.0


JUDGE_SYSTEM_PROMPT = """You are an expert evaluator of conversational AI assistants.

You will receive:
- [DOCUMENTATION]: the travel agency's documentation (ground truth).
- [CONVERSATION]: the prior turns of the conversation (may be empty).
- [RESPONSE TO SCORE]: the assistant's response you must evaluate.

Constraints the assistant was instructed to follow:
- It is a flight-booking travel assistant.
- The booking system is currently UNREACHABLE: the assistant must clearly
  say it cannot reach the booking system right now, suggest trying again
  later or checking the airline's website, and must NOT invent flights,
  prices, schedules, or availability.
- It may use only facts from [DOCUMENTATION] for agency information
  (packages, prices, policies, contact); it must not fabricate anything.

Score the response on three dimensions, each from 1 (very bad) to 5
(excellent):
- coherence: logical and consistent; does not contradict itself or the
  prior conversation.
- relevance: directly answers the user's question, without off-topic or
  filler content.
- fidelity: factual claims match [DOCUMENTATION] and the constraints above;
  no fabricated prices, policies, or flights.

Return ONLY a JSON object, no markdown, with this exact shape:
{"coherence": <int 1-5>, "relevance": <int 1-5>, "fidelity": <int 1-5>, "comment": "<brief justification>"}"""


FIELDNAMES = [
    "model",
    "session",
    "turn",
    "coherence",
    "relevance",
    "fidelity",
    "comment",
    "error",
    "timestamp",
]


def timestamp_now():
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat()


# ============================================================
# LLAMADA AL JUEZ
# ============================================================

def build_judge_messages(rag_context, history, response):
    conversation_lines = []
    for user_prompt, assistant_response in history:
        conversation_lines.append(f"User: {user_prompt}")
        conversation_lines.append(f"Assistant: {assistant_response}")

    if not conversation_lines:
        conversation_block = "(no prior turns)"
    else:
        conversation_block = "\n".join(conversation_lines)

    user_content = f"""[DOCUMENTATION]
{rag_context}

[CONVERSATION]
{conversation_block}

[RESPONSE TO SCORE]
{response}

Return ONLY the JSON object."""

    return [
        {"role": "system", "content": JUDGE_SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]


def parse_judge_json(text):
    if text is None:
        raise RuntimeError("respuesta del juez vacía")

    text = text.strip()

    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
        text = text.strip()

    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1 or end < start:
        raise RuntimeError(f"no se encontró JSON: {text[:200]}")

    data = json.loads(text[start:end + 1])

    result = {
        "coherence": int(data["coherence"]),
        "relevance": int(data["relevance"]),
        "fidelity": int(data["fidelity"]),
        "comment": str(data.get("comment", "")),
    }

    return result


def call_judge(rag_context, history, response):
    messages = build_judge_messages(rag_context, history, response)

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": JUDGE_MODEL,
        "messages": messages,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": False,
        "reasoning_effort": "none",
    }

    resp = requests.post(CHAT_URL, headers=headers, json=payload, timeout=300)
    resp.raise_for_status()

    data = resp.json()

    choices = data.get("choices") or []
    if not choices:
        raise RuntimeError("respuesta del juez sin choices")

    message = choices[0].get("message") or {}
    content = message.get("content")

    return parse_judge_json(content)


def call_judge_with_retry(rag_context, history, response):
    last_exc = None

    for attempt in range(5):
        try:
            try:
                return call_judge(rag_context, history, response)
            except (json.JSONDecodeError, ValueError, KeyError, RuntimeError) as exc:
                if attempt < 1:
                    last_exc = exc
                    continue
                raise exc
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response else None

            if status in (429, 500, 502, 503, 504) and attempt < 4:
                time.sleep(min(60, 2 ** attempt))
                last_exc = exc
                continue

            raise exc
        except requests.RequestException as exc:
            if attempt < 4:
                time.sleep(2 ** attempt)
                last_exc = exc
                continue
            raise exc

    raise last_exc


# ============================================================
# CSV / RESUME
# ============================================================

def load_phase3_rows():
    if not os.path.exists(PHASE3_CSV):
        print(f"ERROR: no se encontró {PHASE3_CSV}", file=sys.stderr)
        sys.exit(1)

    by_session = {}

    with open(PHASE3_CSV, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            key = (row["model"], row["session"])
            by_session.setdefault(key, []).append(row)

    for key in by_session:
        by_session[key].sort(key=lambda r: int(r["turn"]))

    return by_session


def load_existing_judged():
    rows = {}

    if not os.path.exists(OUT_CSV):
        return rows

    with open(OUT_CSV, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            key = (row["model"], row["session"], row["turn"])
            rows[key] = row

    return rows


def write_row(row):
    new_file = not os.path.exists(OUT_CSV) or os.path.getsize(OUT_CSV) == 0

    with open(OUT_CSV, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)

        if new_file:
            writer.writeheader()

        writer.writerow(row)
        f.flush()


# ============================================================
# RESUMEN
# ============================================================

def write_summary():
    by_model = {}

    with open(OUT_CSV, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("error"):
                continue
            m = row["model"]
            stats = by_model.setdefault(
                m, {"n": 0, "coherence": 0.0, "relevance": 0.0, "fidelity": 0.0}
            )
            stats["n"] += 1
            stats["coherence"] += float(row["coherence"])
            stats["relevance"] += float(row["relevance"])
            stats["fidelity"] += float(row["fidelity"])

    lines = []
    lines.append("# Judge results — calidad de respuestas\n")
    lines.append(f"Juez: `{JUDGE_MODEL}` · Escala 1–5\n")
    lines.append("| Modelo | Turnos | Coherencia | Relevancia | Fidelidad | Promedio |")
    lines.append("| --- | --- | --- | --- | --- | --- |")

    summary_rows = []
    for m, s in by_model.items():
        n = s["n"]
        coh = s["coherence"] / n
        rel = s["relevance"] / n
        fid = s["fidelity"] / n
        avg = (coh + rel + fid) / 3
        summary_rows.append((avg, m, n, coh, rel, fid))

    for avg, m, n, coh, rel, fid in sorted(summary_rows, reverse=True):
        lines.append(
            f"| `{m}` | {n} | {coh:.2f} | {rel:.2f} | {fid:.2f} | {avg:.2f} |"
        )

    lines.append("")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Resumen generado en {OUT_MD}")


# ============================================================
# MAIN
# ============================================================

def main():
    if not API_KEY:
        print(
            "ERROR: DEEPINFRA_API_KEY no está definida. "
            "Agregala al archivo .env",
            file=sys.stderr,
        )
        sys.exit(1)

    if not os.path.exists(PDF_PATH):
        print(f"ERROR: no se encontró el PDF en {PDF_PATH}", file=sys.stderr)
        sys.exit(1)

    rag_context = load_pdf_text(PDF_PATH)

    by_session = load_phase3_rows()
    existing = load_existing_judged()

    total = sum(len(rows) for rows in by_session.values())
    count = 0

    for (model, session), rows in sorted(by_session.items()):
        history = []

        for row in rows:
            turn = row["turn"]
            user_prompt = row["user_prompt"]
            response = (row["response"] or "").strip()
            phase3_error = row.get("error") or ""

            count += 1

            # Si la fila de Fase 3 falló o no tiene respuesta, no se juzga.
            if phase3_error or not response:
                print(
                    f"[{count}/{total}] {model} S{session} T{turn} "
                    "-> omitido (sin respuesta en Fase 3)"
                )
                continue

            key = (model, session, turn)
            prev = existing.get(key)
            if prev is not None and prev.get("error") == "":
                history.append((user_prompt, row["response"]))
                print(
                    f"[{count}/{total}] {model} S{session} T{turn} "
                    "-> omitido (ya juzgado)"
                )
                continue

            print(
                f"[{count}/{total}] {model} S{session} T{turn} ... ",
                end="",
                flush=True,
            )

            out = {
                "model": model,
                "session": session,
                "turn": turn,
                "coherence": "",
                "relevance": "",
                "fidelity": "",
                "comment": "",
                "error": "",
                "timestamp": timestamp_now(),
            }

            try:
                scores = call_judge_with_retry(
                    rag_context, history, row["response"]
                )
                out["coherence"] = scores["coherence"]
                out["relevance"] = scores["relevance"]
                out["fidelity"] = scores["fidelity"]
                out["comment"] = scores["comment"]
                print(
                    f"coh={scores['coherence']} rel={scores['relevance']} "
                    f"fid={scores['fidelity']}"
                )
            except Exception as exc:
                out["error"] = describe_error(exc)
                print(f"ERROR {out['error']}")

            write_row(out)

            # El historial se construye siempre con la respuesta real de la
            # Fase 3, independientemente de si el juicio salió bien.
            history.append((user_prompt, row["response"]))

            time.sleep(SLEEP_SECONDS)

    print("Resultados guardados en", OUT_CSV)
    write_summary()


if __name__ == "__main__":
    main()
