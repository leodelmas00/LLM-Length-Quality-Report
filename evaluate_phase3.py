"""
Fase 3 — Evaluación con 20 user prompts, RAG e historial.

Para cada uno de los 10 modelos seleccionados se corren 4 sesiones
independientes de 5 turnos (historial propio por sesión). Cada sesión
usa una combinación longitud x formalidad distinta:

    Sesión 1: Short / Formal   -> prompts 1-5
    Sesión 2: Short / Informal -> prompts 6-10
    Sesión 3: Long  / Formal   -> prompts 11-15
    Sesión 4: Long  / Informal -> prompts 16-20

Cada turno incluye el system prompt experimental, el escenario
(sistema de reservas caído) y el texto completo del PDF de la agencia
como contexto RAG. Se guardan las respuestas en `phase3_results.csv`
para revisión posterior (sin evaluar formalidad ni coherencia acá).

Ejecutar con:

    python evaluate_phase3.py

Requisitos: `pip install -r requirements.txt` y definir
`DEEPINFRA_API_KEY` en `.env`.
"""

import csv
import os
import re
import sys
import time

import requests

# Reutiliza bloques de prompt y helpers de la Fase 1.
from test_models import (
    ANTI_INTERFERENCE_GUARDRAIL,
    API_KEY,
    BASE_PROMPT,
    CHAT_URL,
    FORMALITY_FORMAL_PROMPT,
    FORMALITY_INFORMAL_PROMPT,
    LENGTH_LONG_DEFINITION,
    LENGTH_SHORT_PROMPT,
    SCENARIO_PROMPT,
    describe_error,
    word_count,
)


PDF_PATH = os.getenv("PDF_PATH", "SkyRouteTravelAgency.pdf")

CSV_FILE = os.getenv("PHASE3_CSV_FILE", "phase3_results.csv")

SLEEP_SECONDS = float(os.getenv("SLEEP_SECONDS", "0.2"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "512"))
TEMPERATURE = 0.0


# ============================================================
# MODELOS (los 10 que pasaron la Fase 2)
# ============================================================

MODELS = [
    "Qwen/Qwen3.5-9B",
    "Qwen/Qwen3.6-35B-A3B",
    "Qwen/Qwen3.8-Flash",
    "deepseek-ai/DeepSeek-V4.1-Flash",
    "deepseek-ai/DeepSeek-V4.1-Flash-1017",
    "google/gemini-3.1-flash-lite",
    "google/gemma-4-26B-A4B-it",
    "google/gemma-4-31B-it-Ultra",
    "google/gemma-4-31B-it-turbo",
    "openai/gpt-oss-120b",
]


# ============================================================
# USER PROMPTS
# ============================================================

USER_PROMPTS = [
    "Hi! I need to book a flight from Buenos Aires to Mexico City, "
    "leaving next Friday. What do you have?",
    "How much is a round trip to Cancun around New Year's?",
    "Do you have any direct flights, or do I have to stop somewhere?",
    "That sounds good, but can you see if there's anything cheaper? "
    "I'm on a bit of a budget.",
    "Which airlines do you work with? I'd rather avoid the really "
    "cheap ones.",
    "Do the tickets include checked baggage, or is that paid "
    "separately?",
    "I'd like a window seat if possible. Can you arrange that?",
    "What if I need to change the return date later? Is there a fee?",
    "How do I pay? Do you take credit card or bank transfer?",
    "Can I get a refund if something comes up and I can't travel?",
    "We're actually 4 people going. Can you book us all together?",
    "Is there a hotel you'd recommend near the beach? Something not "
    "too expensive.",
    "Do you also arrange tours or activities there? Like visiting "
    "the ruins?",
    "How early should I get to the airport for an international "
    "flight?",
    "My passport expires in 5 months. Will that be a problem for "
    "Mexico?",
    "Do I need any vaccines or anything special to travel?",
    "Actually, forget Mexico. What about going to Madrid instead, "
    "same dates?",
    "I'm traveling with a baby. Is there a discount or special "
    "seating?",
    "The price changed from what you quoted me yesterday. Why is "
    "that?",
    "Alright, I think I'm ready. Let's book it. What info do you "
    "need from me?",
]


# ============================================================
# SESIONES (4 combos x 5 prompts)
# ============================================================

SESSIONS = [
    (1, "Short", "Formal", USER_PROMPTS[0:5]),
    (2, "Short", "Informal", USER_PROMPTS[5:10]),
    (3, "Long", "Formal", USER_PROMPTS[10:15]),
    (4, "Long", "Informal", USER_PROMPTS[15:20]),
]


# ============================================================
# RAG: texto completo del PDF
# ============================================================

def load_pdf_text(path):
    """
    Extrae el texto completo del PDF y normaliza el whitespace
    (mismo criterio que rag.py de ChatbotTest).
    """

    from pypdf import PdfReader

    reader = PdfReader(path)

    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            pages.append(text)

    return "\n\n".join(pages)


# ============================================================
# CONSTRUCCIÓN DEL SYSTEM PROMPT
# ============================================================

def build_system_prompt(length, formality, user_prompt):
    if length == "Short":
        length_block = LENGTH_SHORT_PROMPT
    else:
        length_block = LENGTH_LONG_DEFINITION

    if formality == "Formal":
        formality_block = FORMALITY_FORMAL_PROMPT
    else:
        formality_block = FORMALITY_INFORMAL_PROMPT

    return f"""{BASE_PROMPT}

{length_block}

{formality_block}

{ANTI_INTERFERENCE_GUARDRAIL}

[TASK]
{user_prompt}"""


# ============================================================
# LLAMADA A DEEPINFRA
# ============================================================

def call_turn(model, length, formality, user_prompt, history, rag_context):
    """
    Envía un turno al modelo. `history` es la lista de mensajes
    previos de la sesión (user/assistant). Devuelve (content, latency_ms).
    """

    system_prompt = build_system_prompt(length, formality, user_prompt)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "system", "content": SCENARIO_PROMPT},
        {
            "role": "system",
            "content": (
                "Relevant information from the travel agency "
                "documentation:\n\n" + rag_context
            ),
        },
    ]

    messages.extend(history)
    messages.append({"role": "user", "content": user_prompt})

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": False,
        "reasoning_effort": "none",
    }

    start = time.perf_counter()
    resp = requests.post(CHAT_URL, headers=headers, json=payload, timeout=300)
    latency_ms = (time.perf_counter() - start) * 1000

    resp.raise_for_status()

    data = resp.json()

    choices = data.get("choices") or []
    if not choices:
        raise RuntimeError("respuesta sin choices")

    message = choices[0].get("message") or {}

    content = message.get("content")
    if content is None:
        content = (
            message.get("reasoning_content")
            or message.get("reasoning")
        )

    if content is None:
        raise RuntimeError("respuesta sin content")

    return content, latency_ms


def call_with_retry(model, length, formality, user_prompt, history, rag_context):
    """
    Reintenta en 429/5xx y errores de red con backoff exponencial.
    """

    last_exc = None

    for attempt in range(5):
        try:
            return call_turn(
                model, length, formality, user_prompt, history, rag_context
            )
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
# CSV (incremental, con resume por turno)
# ============================================================

FIELDNAMES = [
    "model",
    "session",
    "length",
    "formality",
    "turn",
    "user_prompt",
    "response",
    "word_count",
    "latency_ms",
    "error",
    "timestamp",
]


def timestamp_now():
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat()


def load_existing_rows():
    """
    Devuelve un dict (model, session, turn) -> fila para las filas ya
    guardadas en el CSV (se usan las exitosas para reconstruir
    historial y omitir llamadas; las fallidas se reintentan).
    """

    rows = {}

    if not os.path.exists(CSV_FILE):
        return rows

    with open(CSV_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            key = (row["model"], row["session"], row["turn"])
            rows[key] = row

    return rows


def write_row(row):
    new_file = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0

    with open(CSV_FILE, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)

        if new_file:
            writer.writeheader()

        writer.writerow(row)
        f.flush()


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
        print(
            f"ERROR: no se encontró el PDF en {PDF_PATH}",
            file=sys.stderr,
        )
        sys.exit(1)

    rag_context = load_pdf_text(PDF_PATH)
    print(f"PDF cargado: {PDF_PATH} ({len(rag_context)} chars)")

    existing = load_existing_rows()

    total = len(MODELS) * sum(len(s[3]) for s in SESSIONS)
    count = 0

    for model in MODELS:
        for session_num, length, formality, prompts in SESSIONS:
            history = []

            for turn, user_prompt in enumerate(prompts, start=1):
                count += 1
                key = (model, str(session_num), str(turn))

                prev = existing.get(key)
                if prev is not None and prev.get("error") == "":
                    history.append(
                        {"role": "user", "content": user_prompt}
                    )
                    history.append(
                        {"role": "assistant", "content": prev["response"]}
                    )
                    print(
                        f"[{count}/{total}] {model} S{session_num} T{turn} "
                        "-> omitido (ya registrado)"
                    )
                    continue

                print(
                    f"[{count}/{total}] {model} "
                    f"S{session_num} {length}/{formality} T{turn} ... ",
                    end="",
                    flush=True,
                )

                row = {
                    "model": model,
                    "session": session_num,
                    "length": length,
                    "formality": formality,
                    "turn": turn,
                    "user_prompt": user_prompt,
                    "response": "",
                    "word_count": "",
                    "latency_ms": "",
                    "error": "",
                    "timestamp": timestamp_now(),
                }

                try:
                    content, latency_ms = call_with_retry(
                        model,
                        length,
                        formality,
                        user_prompt,
                        history,
                        rag_context,
                    )
                    words = word_count(content)
                    row["response"] = content
                    row["word_count"] = words
                    row["latency_ms"] = round(latency_ms, 1)
                    history.append(
                        {"role": "user", "content": user_prompt}
                    )
                    history.append(
                        {"role": "assistant", "content": content}
                    )
                    print(f"{words} palabras, {latency_ms / 1000:.2f} s")
                except Exception as exc:
                    row["error"] = describe_error(exc)
                    print(f"ERROR {row['error']}")

                write_row(row)

                time.sleep(SLEEP_SECONDS)

    print("Resultados guardados en", CSV_FILE)


if __name__ == "__main__":
    main()
