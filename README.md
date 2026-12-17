# TestingModels

Experimento para seleccionar, entre los modelos *text-generation* de DeepInfra, el más adecuado para un chatbot de reservas de viajes. El proceso se divide en 3 fases (ver `informe.md`).

## Requisitos

- Python 3.12
- API key de DeepInfra

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copiá `.env.example` a `.env` y agregá tu key:

```bash
cp .env.example .env
```

`.env`:

```
DEEPINFRA_API_KEY=tu_key
```

## Scripts

| Script | Función |
| --- | --- |
| `test_models.py` | Fase 1: lista los modelos text-generation y prueba las 4 combinaciones de longitud × formalidad. Genera `results.csv` y `resultados.md`. |
| `evaluate_phase3.py` | Fase 3: 10 modelos × 4 sesiones × 5 prompts, con RAG (PDF) e historial. Genera `phase3_results.csv`. |
| `judge.py` | Evalúa la calidad de respuestas con LLM-as-Judge (`DeepSeek-V4-Pro`). Genera `judge_results.csv` y `judge_results.md`. |

## Ejecución

```bash
python test_models.py
python evaluate_phase3.py
python judge.py
```

## Archivos de datos

- `SkyRouteTravelAgency.pdf`: documento de la agencia usado como RAG.
- `results.csv` / `resultados.md`: resultados de la Fase 1.
- `phase3_results.csv`: respuestas de la Fase 3.
- `judge_results.csv` / `judge_results.md`: puntuaciones de calidad.
- `informe.md`: informe final del experimento.
