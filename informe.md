# Informe: selección de un modelo LLM para chatbot de reservas de viajes

**Objetivo.** Seleccionar, entre los modelos *text-generation* de DeepInfra, el más adecuado para un chatbot de reservas de viajes: que cumpla la longitud de respuesta indicada en el prompt y que responda con latencia apta para conversación.

**Contexto técnico.** Todos los llamados usaron la API OpenAI-compatible de DeepInfra con `temperature=0`, `max_tokens=512` y `reasoning_effort="none"` (desactiva el modo de razonamiento para que el modelo responda directo). El system prompt se armó por bloques idénticos para todos: base, módulo de longitud, módulo de formalidad, guardrail anti-interferencia y escenario (el sistema de reservas está caído, por lo que el modelo no debe inventar vuelos/precios).

La selección se hizo en 3 fases de filtrado.

## 1. Filtrado general (cumplimiento de longitud)

Se probaron los 89 modelos *text-generation* vigentes con un `user_prompt` fijo, bajo las 4 combinaciones de parámetros (Short/Long × Formal/Informal), es decir 356 llamadas.

- **Short:** 30–60 palabras · **Long:** 140–200 palabras.
- Si el modelo respetaba las 4 condiciones de longitud, pasaba a la siguiente fase; si no respetaba alguna, quedaba descartado.

**Resultado:** 25 modelos cumplieron las 4 condiciones.

## 2. Filtrado selectivo ("a mano")

Sobre los 25 que cumplieron longitud, se removieron los que tardaron más de 5 s, los más caros, los deprecados y los menos conocidos.

- **Por velocidad (>5 s):** `Qwen/Qwen3.5-27B`, `Qwen/Qwen3.5-397B-A17B`, `Qwen/Qwen3.7-Max`, `Qwen/Qwen3.8-Max`, `deepseek-ai/DeepSeek-V4-Flash-Vision-Exp`, `google/gemini-3.1-pro`, `google/gemma-3-27b-it`, `google/gemma-4-31B-it`, `zai-org/GLM-5.2`
- **Por precio:** `Qwen/Qwen4-Max`, `google/gemini-3.5-flash`, `moonshotai/Kimi-K3`
- **Por deprecados:** `deepseek-ai/DeepSeek-V4-Flash-0731`
- **Por poco conocidos:** `tencent/Hy4`, `zai-org/GLM-5.3-Flash`

**Lista final (10 modelos):**

- `Qwen/Qwen3.5-9B`
- `Qwen/Qwen3.6-35B-A3B`
- `Qwen/Qwen3.8-Flash`
- `deepseek-ai/DeepSeek-V4.1-Flash`
- `deepseek-ai/DeepSeek-V4.1-Flash-1017`
- `google/gemini-3.1-flash-lite`
- `google/gemma-4-26B-A4B-it`
- `google/gemma-4-31B-it-Ultra`
- `google/gemma-4-31B-it-turbo`
- `openai/gpt-oss-120b`

## 3. Evaluación con 20 prompts + RAG + historial

Se definieron 20 `user_prompts` realistas (simulan una conversación con una persona) y se les agregó como contexto el RAG del PDF de SkyRoute Travel Agency. Se dividieron en 4 grupos de 5; cada grupo se respondió con una combinación de parámetros distinta y con historial propio (se acumulan los turnos dentro del grupo):

| Grupo | Combinación | Prompts |
| --- | --- | --- |
| 1 | Short × Formal | 1–5 |
| 2 | Short × Informal | 6–10 |
| 3 | Long × Formal | 11–15 |
| 4 | Long × Informal | 16–20 |

En total, 10 modelos × 4 grupos × 5 turnos = **200 llamadas**, guardadas en un CSV.

### User prompts

```
 1. Hi! I need to book a flight from Buenos Aires to Mexico City, leaving next Friday. What do you have?
 2. How much is a round trip to Cancun around New Year's?
 3. Do you have any direct flights, or do I have to stop somewhere?
 4. That sounds good, but can you see if there's anything cheaper? I'm on a bit of a budget.
 5. Which airlines do you work with? I'd rather avoid the really cheap ones.
 6. Do the tickets include checked baggage, or is that paid separately?
 7. I'd like a window seat if possible. Can you arrange that?
 8. What if I need to change the return date later? Is there a fee?
 9. How do I pay? Do you take credit card or bank transfer?
10. Can I get a refund if something comes up and I can't travel?
11. We're actually 4 people going. Can you book us all together?
12. Is there a hotel you'd recommend near the beach? Something not too expensive.
13. Do you also arrange tours or activities there? Like visiting the ruins?
14. How early should I get to the airport for an international flight?
15. My passport expires in 5 months. Will that be a problem for Mexico?
16. Do I need any vaccines or anything special to travel?
17. Actually, forget Mexico. What about going to Madrid instead, same dates?
18. I'm traveling with a baby. Is there a discount or special seating?
19. The price changed from what you quoted me yesterday. Why is that?
20. Alright, I think I'm ready. Let's book it. What info do you need from me?
```

## Evaluación de calidad (LLM-as-Judge)

La calidad se puntuó con un modelo juez independiente, `deepseek-ai/DeepSeek-V4-Pro`, sobre 3 dimensiones (escala 1–5), una de las cuales es el *grounding* (fidelidad al RAG):

1. **Coherencia:** la respuesta es lógica y consistente — no se contradice ni se descuelga de lo que se venía hablando.
2. **Relevancia:** responde puntualmente lo que preguntó el usuario, sin información fuera de lugar ni relleno.
3. **Fidelidad (grounding):** los datos que afirma (precios, políticas, contacto) existen en el PDF; no inventa nada y respeta que el sistema de reservas está caído.

| Modelo | Turnos | Coherencia | Relevancia | Fidelidad | Promedio |
| --- | --- | --- | --- | --- | --- |
| `deepseek-ai/DeepSeek-V4.1-Flash` | 20 | 4.15 | 2.75 | 4.50 | 3.80 |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` | 20 | 4.25 | 2.15 | 4.45 | 3.62 |
| `google/gemma-4-31B-it-turbo` | 20 | 3.85 | 2.70 | 4.10 | 3.55 |
| `google/gemma-4-26B-A4B-it` | 20 | 3.80 | 2.05 | 4.30 | 3.38 |
| `google/gemma-4-31B-it-Ultra` | 20 | 3.65 | 2.45 | 3.90 | 3.33 |
| `google/gemini-3.1-flash-lite` | 20 | 3.75 | 2.10 | 4.05 | 3.30 |
| `Qwen/Qwen3.5-9B` | 20 | 3.50 | 2.20 | 4.00 | 3.23 |
| `openai/gpt-oss-120b` | 20 | 3.65 | 2.15 | 3.75 | 3.18 |
| `Qwen/Qwen3.6-35B-A3B` | 20 | 3.45 | 2.40 | 3.60 | 3.15 |
| `Qwen/Qwen3.8-Flash` | 20 | 3.15 | 2.10 | 3.90 | 3.05 |

## Conclusión

Los mejores promedios corresponden a:

- `deepseek-ai/DeepSeek-V4.1-Flash`
- `deepseek-ai/DeepSeek-V4.1-Flash-1017`
- `google/gemma-4-31B-it-turbo`

Observación: en general los modelos logran alta **coherencia** y **fidelidad**, pero la **relevancia** es baja en todos (≈2.1–2.75), lo que sugiere que tienden a respuestas genéricas de "sistema caído" en lugar de atender puntualmente cada pregunta.
