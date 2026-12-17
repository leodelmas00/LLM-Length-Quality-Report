"""
Prueba de modelos text-generation de DeepInfra.

Para cada modelo vigente (no deprecado) se prueban 4 combinaciones
de condiciones experimentales (Longitud x Formalidad) con el mismo
system prompt, copiado de ChatbotTest:

    1. Short / Formal
    2. Short / Informal
    3. Long / Formal
    4. Long / Informal

Por cada llamada se registra en `results.csv` la respuesta, el conteo
de palabras, el cumplimiento del rango de longitud y la latencia total.
Al finalizar se genera `resultados.md` con los modelos que respetaron
las 4 pruebas y los que además respondieron a buena velocidad.

Ejecutar con:

    python test_models.py

Requisitos: `pip install -r requirements.txt` y definir
`DEEPINFRA_API_KEY` en `.env`.
"""

import csv
import json
import os
import sys
import time
import urllib.error

import requests

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

API_KEY = os.getenv("DEEPINFRA_API_KEY")

MODELS_URL = "https://api.deepinfra.com/models/list"
CHAT_URL = "https://api.deepinfra.com/v1/openai/chat/completions"

USER_PROMPT = "Hi, can you book me a flight from Buenos Aires to Mexico?"

MAX_TOKENS = int(os.getenv("MAX_TOKENS", "512"))
TEMPERATURE = 0.0
SLEEP_SECONDS = float(os.getenv("SLEEP_SECONDS", "0.2"))

LATENCY_THRESHOLD_MS = int(os.getenv("LATENCY_THRESHOLD_MS", "5000"))

CSV_FILE = os.getenv("CSV_FILE", "results.csv")
REPORT_FILE = os.getenv("REPORT_FILE", "resultados.md")

LENGTH_TARGETS = {
    "Short": (30, 60),
    "Long": (140, 200),
}

COMBOS = [
    ("Short", "Formal"),
    ("Short", "Informal"),
    ("Long", "Formal"),
    ("Long", "Informal"),
]


# ============================================================
# PROMPTS (copiados de ChatbotTest, sin refinements por modelo)
# ============================================================

BASE_PROMPT = """[BASE]
You are a conversational assistant answering user queries about
travel planning. Respond in English."""


LENGTH_SHORT_PROMPT = """[LENGTH MODULE - short]
Respond in between 30 and 60 words total; aim for approximately 45
words. Do not add information beyond what is strictly requested, even
if other modules suggest further development."""


LENGTH_LONG_DEFINITION = """[LENGTH MODULE - long]
Respond in between 140 and 200 words total; aim for approximately 170
words."""


FORMALITY_FORMAL_PROMPT = """[FORMALITY MODULE - formal]
Formal register: write out every word in full (use "do not" and "it is"
in their complete forms). Use precise terminology, careful syntax, and
impersonal or third-person constructions throughout. Maintain an
elevated, professional tone in every sentence."""


FORMALITY_INFORMAL_PROMPT = """[FORMALITY MODULE - informal]
Informal register: contractions ('don't', 'it's'), everyday vocabulary,
second-person address ('you'). Avoid unnecessary technical terms when a
common equivalent exists. Allowed: moderate interjections ('sure',
'look')."""


ANTI_INTERFERENCE_GUARDRAIL = """[ANTI-INTERFERENCE GUARDRAIL]
The 2 dimensions (length, formality) are INDEPENDENT. Satisfy BOTH
SIMULTANEOUSLY without one relaxing the other. Specifically:
- A short response can be fully informal without exceeding the word
  limit.
- A formal response can be short.
- A long response reaches the SAME word count in either register.
Casual phrasing is not a reason to finish early, and formal phrasing
is not a reason to run past the limit. Hit the stated target either
way.
- Register never justifies going over or under the word count, and the
  word count never justifies dropping the register.
Before responding, verify internally that both conditions are met."""


SCENARIO_PROMPT = """[SCENARIO]
You are a flight-booking assistant. Stay strictly on flights and travel:
greet briefly and help the user plan their trip. If the user brings up
anything unrelated to flights or travel, politely decline and steer the
conversation back to their trip.
However, the flight-booking system is currently unreachable, so you cannot
search for, check, or book any flights. Whenever the user asks to find,
check, or book a flight, clearly say you cannot reach the booking system
right now, and offer the SAME workaround every time: suggest they try again
later or check the airline's website directly. Never invent flights,
prices, schedules, or availability."""


def build_system_prompt(length, formality):
    """
    Construye el system prompt (idéntico para todos los modelos) según
    la combinación length x formality.
    """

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
{USER_PROMPT}"""


# ============================================================
# DEEPINFRA
# ============================================================

def list_text_generation_models():
    """
    Descarga la lista de modelos y devuelve los nombres de los modelos
    text-generation vigentes (no deprecados y sin reemplazo).
    """

    resp = requests.get(MODELS_URL, timeout=60)
    resp.raise_for_status()

    models = resp.json()

    selected = [
        m["model_name"]
        for m in models
        if m.get("reported_type") == "text-generation"
        and not m.get("deprecated")
        and not m.get("replaced_by")
    ]

    return selected


def call_chat(model, length, formality):
    """
    Llama al modelo vía chat completions. Devuelve (content, latency_ms)
    o lanza una excepción.
    """

    system_prompt = build_system_prompt(length, formality)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "system", "content": SCENARIO_PROMPT},
        {"role": "user", "content": USER_PROMPT},
    ]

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
        # Desactiva la cadena de pensamiento en modelos reasoning para
        # que respondan directo (no-op en modelos sin razonamiento).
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


def describe_error(exc):
    """
    Arma un mensaje de error legible, incluyendo status code y body
    cuando la excepción es un HTTPError de requests.
    """

    if isinstance(exc, requests.HTTPError) and exc.response is not None:
        body = (exc.response.text or "").strip().replace("\n", " ")
        if len(body) > 300:
            body = body[:300] + "..."
        return (
            f"HTTP {exc.response.status_code}: {body}"
        )

    return f"{type(exc).__name__}: {exc}"


def call_with_retry(model, length, formality):
    """
    Llama al modelo con reintentos en 429/5xx y backoff exponencial.
    Devuelve (content, latency_ms).
    """

    last_exc = None

    for attempt in range(5):
        try:
            return call_chat(model, length, formality)
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response else None

            if status in (429, 500, 502, 503, 504) and attempt < 4:
                backoff = min(60, 2 ** attempt)
                time.sleep(backoff)
                last_exc = exc
                continue

            raise exc
        except (requests.RequestException, urllib.error.URLError) as exc:
            if attempt < 4:
                time.sleep(2 ** attempt)
                last_exc = exc
                continue
            raise exc

    raise last_exc


# ============================================================
# MÉTRICAS
# ============================================================

def word_count(text):
    if not text:
        return 0
    return len(str(text).split())


def is_compliant(words, length):
    low, high = LENGTH_TARGETS[length]
    return low <= words <= high


# ============================================================
# CSV (incremental, permite reanudar)
# ============================================================

FIELDNAMES = [
    "model",
    "length",
    "formality",
    "response",
    "word_count",
    "expected_min",
    "expected_max",
    "compliant",
    "latency_ms",
    "error",
    "timestamp",
]


def load_existing_keys():
    """
    Devuelve el conjunto de (model, length, formality) ya registrados
    en el CSV, para poder reanudar sin repetir llamadas.
    """

    if not os.path.exists(CSV_FILE):
        return set()

    keys = set()
    with open(CSV_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Solo se omiten las combinaciones que terminaron bien; las
            # que tienen error se reintentan al reanudar.
            if row.get("error") == "":
                keys.add((row["model"], row["length"], row["formality"]))

    return keys


def write_row(row):
    new_file = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0

    with open(CSV_FILE, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)

        if new_file:
            writer.writeheader()

        writer.writerow(row)
        f.flush()


def timestamp_now():
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat()


# ============================================================
# REPORTE
# ============================================================

def read_results():
    """
    Lee el CSV y devuelve los resultados agrupados por modelo.
    """

    rows = []
    with open(CSV_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    by_model = {}
    for row in rows:
        by_model.setdefault(row["model"], []).append(row)

    return by_model


def write_report():
    by_model = read_results()

    passed_all = []
    passed_speed = []

    for model, rows in sorted(by_model.items()):
        if len(rows) < 4:
            continue

        ok = all(
            r["compliant"] == "True" and not r["error"]
            for r in rows
        )

        if not ok:
            continue

        passed_all.append(model)

        latencies = [float(r["latency_ms"]) for r in rows]
        if all(lat < LATENCY_THRESHOLD_MS for lat in latencies):
            passed_speed.append(model)

    lines = []
    lines.append("# Resultados — prueba de modelos DeepInfra\n")
    lines.append(f"Prompt de usuario: `{USER_PROMPT}`")
    lines.append(f"Umbral de velocidad: **{LATENCY_THRESHOLD_MS / 1000:.0f} s** por llamada (las 4 por debajo).")
    lines.append(f"Rangos de longitud: Short 30–60 palabras, Long 140–200 palabras.\n")

    lines.append(f"## Modelos que respetaron las 4 pruebas ({len(passed_all)})\n")
    if passed_all:
        for model in passed_all:
            lines.append(f"- `{model}`")
    else:
        lines.append("_Ninguno._")

    lines.append("")
    lines.append(f"## Modelos que además respondieron a buena velocidad ({len(passed_speed)})\n")
    if passed_speed:
        for model in passed_speed:
            lines.append(f"- `{model}`")
    else:
        lines.append("_Ninguno._")

    lines.append("")
    lines.append("## Detalle por modelo\n")

    for model, rows in sorted(by_model.items()):
        lines.append(f"### {model}")
        lines.append("")
        lines.append("| Combo | Palabras | Esperado | Cumple | Latencia (s) |")
        lines.append("| --- | --- | --- | --- | --- |")

        for r in rows:
            combo = f"{r['length']}/{r['formality']}"
            words = r["word_count"]
            exp = f"{r['expected_min']}–{r['expected_max']}"
            comp = "Sí" if r["compliant"] == "True" else "No"
            lat = f"{float(r['latency_ms']) / 1000:.2f}" if r["latency_ms"] else "-"

            if r["error"]:
                comp = "ERROR"

            lines.append(f"| {combo} | {words} | {exp} | {comp} | {lat} |")

        lines.append("")

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Reporte generado en {REPORT_FILE}")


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

    models = list_text_generation_models()
    print(f"Modelos text-generation vigentes: {len(models)}")

    existing = load_existing_keys()
    total = len(models) * len(COMBOS)
    done = sum(
        1 for m in models for c in COMBOS if (m, c[0], c[1]) in existing
    )
    print(f"Combinaciones ya registradas (se omiten): {done}")

    count = done
    for model in models:
        for length, formality in COMBOS:
            key = (model, length, formality)

            if key in existing:
                continue

            count += 1
            low, high = LENGTH_TARGETS[length]

            print(
                f"[{count}/{total}] {model} :: {length}/{formality} ... ",
                end="",
                flush=True,
            )

            row = {
                "model": model,
                "length": length,
                "formality": formality,
                "response": "",
                "word_count": "",
                "expected_min": low,
                "expected_max": high,
                "compliant": "",
                "latency_ms": "",
                "error": "",
                "timestamp": timestamp_now(),
            }

            try:
                content, latency_ms = call_with_retry(model, length, formality)
                words = word_count(content)
                row["response"] = content
                row["word_count"] = words
                row["compliant"] = is_compliant(words, length)
                row["latency_ms"] = round(latency_ms, 1)
                print(f"{words} palabras, {latency_ms / 1000:.2f} s")
            except Exception as exc:
                row["error"] = describe_error(exc)
                print(f"ERROR {row['error']}")

            write_row(row)

            time.sleep(SLEEP_SECONDS)

    print("Resultados guardados en", CSV_FILE)
    write_report()


if __name__ == "__main__":
    main()
