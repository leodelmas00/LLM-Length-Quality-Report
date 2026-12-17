# Resultados — prueba de modelos DeepInfra

Prompt de usuario: `Hi, can you book me a flight from Buenos Aires to Mexico?`
Umbral de velocidad: **5 s** por llamada (las 4 por debajo).
Rangos de longitud: Short 30–60 palabras, Long 140–200 palabras.

## Modelos que respetaron las 4 pruebas (25)

- `Qwen/Qwen3.5-27B`
- `Qwen/Qwen3.5-397B-A17B`
- `Qwen/Qwen3.5-9B`
- `Qwen/Qwen3.6-35B-A3B`
- `Qwen/Qwen3.7-Max`
- `Qwen/Qwen3.8-Flash`
- `Qwen/Qwen3.8-Max`
- `Qwen/Qwen4-Max`
- `deepseek-ai/DeepSeek-V4-Flash-0731`
- `deepseek-ai/DeepSeek-V4-Flash-Vision-Exp`
- `deepseek-ai/DeepSeek-V4.1-Flash`
- `deepseek-ai/DeepSeek-V4.1-Flash-1017`
- `google/gemini-3.1-flash-lite`
- `google/gemini-3.1-pro`
- `google/gemini-3.5-flash`
- `google/gemma-3-27b-it`
- `google/gemma-4-26B-A4B-it`
- `google/gemma-4-31B-it`
- `google/gemma-4-31B-it-Ultra`
- `google/gemma-4-31B-it-turbo`
- `moonshotai/Kimi-K3`
- `openai/gpt-oss-120b`
- `tencent/Hy4`
- `zai-org/GLM-5.2`
- `zai-org/GLM-5.3-Flash`

## Modelos que además respondieron a buena velocidad (16)

- `Qwen/Qwen3.5-9B`
- `Qwen/Qwen3.6-35B-A3B`
- `Qwen/Qwen3.8-Flash`
- `Qwen/Qwen4-Max`
- `deepseek-ai/DeepSeek-V4-Flash-0731`
- `deepseek-ai/DeepSeek-V4.1-Flash`
- `deepseek-ai/DeepSeek-V4.1-Flash-1017`
- `google/gemini-3.1-flash-lite`
- `google/gemini-3.5-flash`
- `google/gemma-4-26B-A4B-it`
- `google/gemma-4-31B-it-Ultra`
- `google/gemma-4-31B-it-turbo`
- `moonshotai/Kimi-K3`
- `openai/gpt-oss-120b`
- `tencent/Hy4`
- `zai-org/GLM-5.3-Flash`

## Detalle por modelo

### ByteDance/Seed-2.0-code

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 36 | 30–60 | Sí | 2.31 |
| Short/Informal | 38 | 30–60 | Sí | 2.27 |
| Long/Formal | 135 | 140–200 | No | 3.64 |
| Long/Informal | 82 | 140–200 | No | 2.88 |

### ByteDance/Seed-2.0-pro

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 37 | 30–60 | Sí | 2.44 |
| Short/Informal | 34 | 30–60 | Sí | 2.59 |
| Long/Formal | 126 | 140–200 | No | 4.66 |
| Long/Informal | 132 | 140–200 | No | 4.92 |

### MiniMaxAI/MiniMax-M3

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 36 | 30–60 | Sí | 1.58 |
| Short/Informal | 37 | 30–60 | Sí | 1.94 |
| Long/Formal | 146 | 140–200 | Sí | 4.47 |
| Long/Informal | 111 | 140–200 | No | 6.34 |

### Qwen/Qwen2.5-72B-Instruct

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 31 | 30–60 | Sí | 1.88 |
| Short/Informal | 30 | 30–60 | Sí | 1.87 |
| Long/Formal | 118 | 140–200 | No | 3.72 |
| Long/Informal | 85 | 140–200 | No | 3.42 |

### Qwen/Qwen3-14B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 39 | 30–60 | Sí | 23.52 |
| Short/Informal | 37 | 30–60 | Sí | 3.72 |
| Long/Formal | 116 | 140–200 | No | 9.61 |
| Long/Informal | 97 | 140–200 | No | 2.91 |

### Qwen/Qwen3-235B-A22B-Instruct-2507

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 0 | 30–60 | No | 1.06 |
| Short/Informal | 32 | 30–60 | Sí | 3.02 |
| Long/Formal | 127 | 140–200 | No | 28.38 |
| Long/Informal | 127 | 140–200 | No | 20.51 |

### Qwen/Qwen3-30B-A3B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 24 | 30–60 | No | 0.83 |
| Short/Informal | 29 | 30–60 | No | 0.81 |
| Long/Formal | 67 | 140–200 | No | 1.06 |
| Long/Informal | 39 | 140–200 | No | 0.94 |

### Qwen/Qwen3-32B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 46 | 30–60 | Sí | 1.38 |
| Short/Informal | 41 | 30–60 | Sí | 1.71 |
| Long/Formal | 97 | 140–200 | No | 5.62 |
| Long/Informal | 90 | 140–200 | No | 2.92 |

### Qwen/Qwen3-Coder-480B-A35B-Instruct-Turbo

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 29 | 30–60 | No | 0.94 |
| Short/Informal | 40 | 30–60 | Sí | 0.96 |
| Long/Formal | 92 | 140–200 | No | 1.29 |
| Long/Informal | 144 | 140–200 | Sí | 2.19 |

### Qwen/Qwen3-Next-80B-A3B-Instruct

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 28 | 30–60 | No | 0.95 |
| Short/Informal | 34 | 30–60 | Sí | 1.23 |
| Long/Formal | 136 | 140–200 | No | 3.08 |
| Long/Informal | 123 | 140–200 | No | 2.68 |

### Qwen/Qwen3-VL-235B-A22B-Instruct

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 40 | 30–60 | Sí | 5.52 |
| Short/Informal | 34 | 30–60 | Sí | 3.18 |
| Long/Formal | 133 | 140–200 | No | 12.15 |
| Long/Informal | 122 | 140–200 | No | 11.93 |

### Qwen/Qwen3-VL-30B-A3B-Instruct

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 30 | 30–60 | Sí | 1.40 |
| Short/Informal | 47 | 30–60 | Sí | 1.60 |
| Long/Formal | 119 | 140–200 | No | 3.76 |
| Long/Informal | 128 | 140–200 | No | 7.50 |

### Qwen/Qwen3.5-27B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 41 | 30–60 | Sí | 2.25 |
| Short/Informal | 44 | 30–60 | Sí | 2.61 |
| Long/Formal | 178 | 140–200 | Sí | 5.63 |
| Long/Informal | 195 | 140–200 | Sí | 6.48 |

### Qwen/Qwen3.5-35B-A3B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 33 | 30–60 | Sí | 2.99 |
| Short/Informal | 37 | 30–60 | Sí | 3.52 |
| Long/Formal | 204 | 140–200 | No | 14.59 |
| Long/Informal | 181 | 140–200 | Sí | 16.06 |

### Qwen/Qwen3.5-397B-A17B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 41 | 30–60 | Sí | 1.68 |
| Short/Informal | 36 | 30–60 | Sí | 7.43 |
| Long/Formal | 184 | 140–200 | Sí | 7.52 |
| Long/Informal | 175 | 140–200 | Sí | 6.67 |

### Qwen/Qwen3.5-9B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 33 | 30–60 | Sí | 1.37 |
| Short/Informal | 40 | 30–60 | Sí | 1.65 |
| Long/Formal | 168 | 140–200 | Sí | 4.16 |
| Long/Informal | 170 | 140–200 | Sí | 4.50 |

### Qwen/Qwen3.6-27B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 46 | 30–60 | Sí | 1.27 |
| Short/Informal | 45 | 30–60 | Sí | 1.47 |
| Long/Formal | 240 | 140–200 | No | 4.45 |
| Long/Informal | 205 | 140–200 | No | 3.16 |

### Qwen/Qwen3.6-35B-A3B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 37 | 30–60 | Sí | 0.96 |
| Short/Informal | 41 | 30–60 | Sí | 0.96 |
| Long/Formal | 185 | 140–200 | Sí | 2.02 |
| Long/Informal | 146 | 140–200 | Sí | 1.52 |

### Qwen/Qwen3.7-Max

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 38 | 30–60 | Sí | 2.67 |
| Short/Informal | 42 | 30–60 | Sí | 2.86 |
| Long/Formal | 165 | 140–200 | Sí | 5.74 |
| Long/Informal | 152 | 140–200 | Sí | 5.12 |

### Qwen/Qwen3.8-27B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 39 | 30–60 | Sí | 1.89 |
| Short/Informal | 38 | 30–60 | Sí | 1.75 |
| Long/Formal | 168 | 140–200 | Sí | 5.09 |
| Long/Informal | 201 | 140–200 | No | 5.76 |

### Qwen/Qwen3.8-Flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 42 | 30–60 | Sí | 1.91 |
| Short/Informal | 39 | 30–60 | Sí | 1.77 |
| Long/Formal | 156 | 140–200 | Sí | 2.83 |
| Long/Informal | 169 | 140–200 | Sí | 3.33 |

### Qwen/Qwen3.8-Max

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 38 | 30–60 | Sí | 2.99 |
| Short/Informal | 34 | 30–60 | Sí | 2.82 |
| Long/Formal | 164 | 140–200 | Sí | 6.17 |
| Long/Informal | 177 | 140–200 | Sí | 8.17 |

### Qwen/Qwen4-Max

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 38 | 30–60 | Sí | 2.30 |
| Short/Informal | 35 | 30–60 | Sí | 2.07 |
| Long/Formal | 168 | 140–200 | Sí | 4.10 |
| Long/Informal | 155 | 140–200 | Sí | 4.10 |

### RadixArk/DaisyRose-27B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 38 | 30–60 | Sí | 0.96 |
| Short/Informal | 38 | 30–60 | Sí | 0.96 |
| Long/Formal | 187 | 140–200 | Sí | 2.34 |
| Long/Informal | 207 | 140–200 | No | 2.60 |

### XiaomiMiMo/MiMo-V2.6-Flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 37 | 30–60 | Sí | 25.29 |
| Short/Informal | 30 | 30–60 | Sí | 4.57 |
| Long/Formal | 114 | 140–200 | No | 9.89 |
| Long/Informal | 78 | 140–200 | No | 4.11 |

### XiaomiMiMo/MiMo-V2.6-Pro

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 42 | 30–60 | Sí | 1.94 |
| Short/Informal | 26 | 30–60 | No | 0.96 |
| Long/Formal | 113 | 140–200 | No | 2.69 |
| Long/Informal | 132 | 140–200 | No | 1.95 |

### anthropic/claude-fable-5

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 59 | 30–60 | Sí | 2.76 |
| Short/Informal | 64 | 30–60 | No | 2.97 |
| Long/Formal | 59 | 140–200 | No | 2.80 |
| Long/Informal | 64 | 140–200 | No | 2.99 |

### anthropic/claude-haiku-4-5

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 124 | 30–60 | No | 2.73 |
| Short/Informal | 124 | 30–60 | No | 2.80 |
| Long/Formal | 124 | 140–200 | No | 3.21 |
| Long/Informal | 124 | 140–200 | No | 3.22 |

### anthropic/claude-opus-4-7

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 83 | 30–60 | No | 2.89 |
| Short/Informal | 80 | 30–60 | No | 2.94 |
| Long/Formal | 67 | 140–200 | No | 2.53 |
| Long/Informal | 95 | 140–200 | No | 3.37 |

### anthropic/claude-opus-4-8

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 70 | 30–60 | No | 2.48 |
| Short/Informal | 66 | 30–60 | No | 2.61 |
| Long/Formal | 63 | 140–200 | No | 2.43 |
| Long/Informal | 66 | 140–200 | No | 2.50 |

### anthropic/claude-opus-5

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 97 | 30–60 | No | 4.39 |
| Short/Informal | 90 | 30–60 | No | 3.82 |
| Long/Formal | 79 | 140–200 | No | 3.58 |
| Long/Informal | 91 | 140–200 | No | 3.75 |

### anthropic/claude-opus-5-5

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 148 | 30–60 | No | 6.12 |
| Short/Informal | 132 | 30–60 | No | 4.84 |
| Long/Formal | 148 | 140–200 | Sí | 4.87 |
| Long/Informal | 136 | 140–200 | No | 4.96 |

### anthropic/claude-sonnet-4-6

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 132 | 30–60 | No | 5.16 |
| Short/Informal | 132 | 30–60 | No | 5.44 |
| Long/Formal | 132 | 140–200 | No | 5.24 |
| Long/Informal | 132 | 140–200 | No | 5.32 |

### anthropic/claude-sonnet-5

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 95 | 30–60 | No | 2.87 |
| Short/Informal | 107 | 30–60 | No | 3.52 |
| Long/Formal | 97 | 140–200 | No | 2.97 |
| Long/Informal | 111 | 140–200 | No | 3.99 |

### anthropic/claude-sonnet-5-5

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 77 | 30–60 | No | 3.12 |
| Short/Informal | 45 | 30–60 | Sí | 2.80 |
| Long/Formal | 82 | 140–200 | No | 2.41 |
| Long/Informal | 65 | 140–200 | No | 3.16 |

### deepseek-ai/DeepSeek-R1-0528

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 51 | 30–60 | Sí | 9.91 |
| Short/Informal | 0 | 30–60 | No | 11.17 |
| Long/Formal | 0 | 140–200 | No | 18.82 |
| Long/Informal | 0 | 140–200 | No | 13.69 |

### deepseek-ai/DeepSeek-V3

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 39 | 30–60 | Sí | 2.98 |
| Short/Informal | 35 | 30–60 | Sí | 1.82 |
| Long/Formal | 108 | 140–200 | No | 9.92 |
| Long/Informal | 113 | 140–200 | No | 7.40 |

### deepseek-ai/DeepSeek-V3.1

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 27 | 30–60 | No | 2.94 |
| Short/Informal | 34 | 30–60 | Sí | 3.10 |
| Long/Formal | 105 | 140–200 | No | 8.87 |
| Long/Informal | 95 | 140–200 | No | 7.72 |

### deepseek-ai/DeepSeek-V3.2

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 40 | 30–60 | Sí | 2.07 |
| Short/Informal | 30 | 30–60 | Sí | 1.75 |
| Long/Formal | 117 | 140–200 | No | 5.44 |
| Long/Informal | 169 | 140–200 | Sí | 8.42 |

### deepseek-ai/DeepSeek-V4-Flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 38 | 30–60 | Sí | 1.64 |
| Short/Informal | 32 | 30–60 | Sí | 1.19 |
| Long/Formal | 139 | 140–200 | No | 1.73 |
| Long/Informal | 114 | 140–200 | No | 1.73 |

### deepseek-ai/DeepSeek-V4-Flash-0731

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 39 | 30–60 | Sí | 0.98 |
| Short/Informal | 35 | 30–60 | Sí | 1.13 |
| Long/Formal | 174 | 140–200 | Sí | 1.97 |
| Long/Informal | 150 | 140–200 | Sí | 1.92 |

### deepseek-ai/DeepSeek-V4-Flash-Vision-Exp

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 38 | 30–60 | Sí | 1.43 |
| Short/Informal | 31 | 30–60 | Sí | 1.74 |
| Long/Formal | 157 | 140–200 | Sí | 3.65 |
| Long/Informal | 171 | 140–200 | Sí | 6.11 |

### deepseek-ai/DeepSeek-V4-Pro

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 41 | 30–60 | Sí | 2.17 |
| Short/Informal | 39 | 30–60 | Sí | 1.80 |
| Long/Formal | 158 | 140–200 | Sí | 4.22 |
| Long/Informal | 101 | 140–200 | No | 3.99 |

### deepseek-ai/DeepSeek-V4-Pro-0813

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 31 | 30–60 | Sí | 2.19 |
| Short/Informal | 26 | 30–60 | No | 1.85 |
| Long/Formal | 146 | 140–200 | Sí | 7.22 |
| Long/Informal | 85 | 140–200 | No | 2.62 |

### deepseek-ai/DeepSeek-V4.1-Flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 30 | 30–60 | Sí | 1.00 |
| Short/Informal | 30 | 30–60 | Sí | 0.92 |
| Long/Formal | 145 | 140–200 | Sí | 1.88 |
| Long/Informal | 161 | 140–200 | Sí | 1.91 |

### deepseek-ai/DeepSeek-V4.1-Flash-1017

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 31 | 30–60 | Sí | 1.16 |
| Short/Informal | 30 | 30–60 | Sí | 0.98 |
| Long/Formal | 143 | 140–200 | Sí | 2.86 |
| Long/Informal | 166 | 140–200 | Sí | 2.77 |

### google/gemini-2.5-flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 39 | 30–60 | Sí | 1.65 |
| Short/Informal | 32 | 30–60 | Sí | 1.44 |
| Long/Formal | 92 | 140–200 | No | 2.13 |
| Long/Informal | 88 | 140–200 | No | 1.78 |

### google/gemini-2.5-pro

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 15 | 30–60 | No | 5.50 |
| Short/Informal | 15 | 30–60 | No | 5.62 |
| Long/Formal | 16 | 140–200 | No | 6.34 |
| Long/Informal | 16 | 140–200 | No | 6.11 |

### google/gemini-3.1-flash-lite

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 47 | 30–60 | Sí | 1.70 |
| Short/Informal | 48 | 30–60 | Sí | 1.63 |
| Long/Formal | 170 | 140–200 | Sí | 2.41 |
| Long/Informal | 164 | 140–200 | Sí | 2.45 |

### google/gemini-3.1-pro

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 48 | 30–60 | Sí | 4.13 |
| Short/Informal | 39 | 30–60 | Sí | 5.02 |
| Long/Formal | 166 | 140–200 | Sí | 4.37 |
| Long/Informal | 165 | 140–200 | Sí | 4.53 |

### google/gemini-3.5-flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 45 | 30–60 | Sí | 1.78 |
| Short/Informal | 43 | 30–60 | Sí | 1.86 |
| Long/Formal | 141 | 140–200 | Sí | 2.40 |
| Long/Informal | 162 | 140–200 | Sí | 2.54 |

### google/gemini-3.7-flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 47 | 30–60 | Sí | 5.08 |
| Short/Informal | 42 | 30–60 | Sí | 5.02 |
| Long/Formal | 165 | 140–200 | Sí | 5.03 |
| Long/Informal | 15 | 140–200 | No | 5.59 |

### google/gemma-3-12b-it

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 42 | 30–60 | Sí | 2.45 |
| Short/Informal | 30 | 30–60 | Sí | 2.11 |
| Long/Formal | 134 | 140–200 | No | 4.02 |
| Long/Informal | 144 | 140–200 | Sí | 6.28 |

### google/gemma-3-27b-it

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 52 | 30–60 | Sí | 2.37 |
| Short/Informal | 52 | 30–60 | Sí | 2.31 |
| Long/Formal | 148 | 140–200 | Sí | 6.85 |
| Long/Informal | 162 | 140–200 | Sí | 6.09 |

### google/gemma-3-4b-it

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 44 | 30–60 | Sí | 1.10 |
| Short/Informal | 34 | 30–60 | Sí | 0.98 |
| Long/Formal | 102 | 140–200 | No | 1.45 |
| Long/Informal | 96 | 140–200 | No | 1.38 |

### google/gemma-4-26B-A4B-it

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 44 | 30–60 | Sí | 0.99 |
| Short/Informal | 44 | 30–60 | Sí | 1.14 |
| Long/Formal | 159 | 140–200 | Sí | 2.86 |
| Long/Informal | 160 | 140–200 | Sí | 2.16 |

### google/gemma-4-31B-it

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 44 | 30–60 | Sí | 1.56 |
| Short/Informal | 45 | 30–60 | Sí | 1.39 |
| Long/Formal | 165 | 140–200 | Sí | 5.96 |
| Long/Informal | 161 | 140–200 | Sí | 6.39 |

### google/gemma-4-31B-it-Ultra

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 44 | 30–60 | Sí | 3.81 |
| Short/Informal | 45 | 30–60 | Sí | 2.29 |
| Long/Formal | 165 | 140–200 | Sí | 2.64 |
| Long/Informal | 163 | 140–200 | Sí | 2.66 |

### google/gemma-4-31B-it-turbo

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 43 | 30–60 | Sí | 1.51 |
| Short/Informal | 42 | 30–60 | Sí | 1.39 |
| Long/Formal | 169 | 140–200 | Sí | 3.40 |
| Long/Informal | 162 | 140–200 | Sí | 4.02 |

### inclusionAI/Ling-3.2-flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 42 | 30–60 | Sí | 1.17 |
| Short/Informal | 43 | 30–60 | Sí | 1.10 |
| Long/Formal | 124 | 140–200 | No | 2.02 |
| Long/Informal | 172 | 140–200 | Sí | 2.18 |

### inclusionAI/LingSante-3.1-air-VL

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 26 | 30–60 | No | 1.01 |
| Short/Informal | 60 | 30–60 | Sí | 1.11 |
| Long/Formal | 59 | 140–200 | No | 1.22 |
| Long/Informal | 70 | 140–200 | No | 1.22 |

### meta-llama/Llama-3.3-70B-Instruct-Turbo

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 31 | 30–60 | Sí | 1.75 |
| Short/Informal | 18 | 30–60 | No | 2.52 |
| Long/Formal | 109 | 140–200 | No | 4.29 |
| Long/Informal | 114 | 140–200 | No | 5.18 |

### meta-llama/Llama-4-Scout-17B-16E-Instruct

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 52 | 30–60 | Sí | 1.31 |
| Short/Informal | 45 | 30–60 | Sí | 1.57 |
| Long/Formal | 109 | 140–200 | No | 2.55 |
| Long/Informal | 111 | 140–200 | No | 4.44 |

### meta-llama/Llama-Guard-4-12B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 1 | 30–60 | No | 0.74 |
| Short/Informal | 1 | 30–60 | No | 0.69 |
| Long/Formal | 1 | 140–200 | No | 0.80 |
| Long/Informal | 1 | 140–200 | No | 0.75 |

### meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 72 | 30–60 | No | 3.12 |
| Short/Informal | 50 | 30–60 | Sí | 4.11 |
| Long/Formal | 147 | 140–200 | Sí | 7.44 |
| Long/Informal | 98 | 140–200 | No | 5.95 |

### meta-models/Muse-Glimmer-30B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 41 | 30–60 | Sí | 2.93 |
| Short/Informal | 43 | 30–60 | Sí | 3.51 |
| Long/Formal | 85 | 140–200 | No | 4.94 |
| Long/Informal | 0 | 140–200 | No | 4.40 |

### mistralai/Mistral-Nemo-Instruct-2407

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 33 | 30–60 | Sí | 6.19 |
| Short/Informal | 20 | 30–60 | No | 1.51 |
| Long/Formal | 56 | 140–200 | No | 6.33 |
| Long/Informal | 76 | 140–200 | No | 6.89 |

### mistralai/Mistral-Small-24B-Instruct-2501

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 33 | 30–60 | Sí | 1.28 |
| Short/Informal | 35 | 30–60 | Sí | 1.13 |
| Long/Formal | 52 | 140–200 | No | 2.22 |
| Long/Informal | 47 | 140–200 | No | 1.25 |

### mistralai/Mistral-Small-3.2-24B-Instruct-2506

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 27 | 30–60 | No | 1.48 |
| Short/Informal | 28 | 30–60 | No | 1.66 |
| Long/Formal | 76 | 140–200 | No | 2.99 |
| Long/Informal | 59 | 140–200 | No | 1.91 |

### moonshotai/Kimi-K2.6

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 36 | 30–60 | Sí | 2.56 |
| Short/Informal | 30 | 30–60 | Sí | 1.71 |
| Long/Formal | 162 | 140–200 | Sí | 8.22 |
| Long/Informal | 137 | 140–200 | No | 6.48 |

### moonshotai/Kimi-K3

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 41 | 30–60 | Sí | 1.29 |
| Short/Informal | 34 | 30–60 | Sí | 1.19 |
| Long/Formal | 149 | 140–200 | Sí | 2.51 |
| Long/Informal | 167 | 140–200 | Sí | 3.22 |

### moonshotai/Kimi-K3.1-Pro

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 36 | 30–60 | Sí | 1.98 |
| Short/Informal | 46 | 30–60 | Sí | 3.57 |
| Long/Formal | 127 | 140–200 | No | 5.85 |
| Long/Informal | 103 | 140–200 | No | 5.51 |

### nvidia/NVIDIA-Nemotron-3-Super-120B-A12B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 31 | 30–60 | Sí | 1.06 |
| Short/Informal | 37 | 30–60 | Sí | 1.14 |
| Long/Formal | 41 | 140–200 | No | 1.21 |
| Long/Informal | 90 | 140–200 | No | 1.68 |

### nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 29 | 30–60 | No | 1.02 |
| Short/Informal | 26 | 30–60 | No | 1.03 |
| Long/Formal | 74 | 140–200 | No | 1.23 |
| Long/Informal | 96 | 140–200 | No | 1.24 |

### nvidia/NVIDIA-Nemotron-3.5-Lightning

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 29 | 30–60 | No | 1.00 |
| Short/Informal | 41 | 30–60 | Sí | 1.06 |
| Long/Formal | 65 | 140–200 | No | 1.30 |
| Long/Informal | 120 | 140–200 | No | 1.97 |

### nvidia/NVIDIA-Nemotron-3.5-Super-VL

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 30 | 30–60 | Sí | 0.80 |
| Short/Informal | 36 | 30–60 | Sí | 0.83 |
| Long/Formal | 74 | 140–200 | No | 1.00 |
| Long/Informal | 82 | 140–200 | No | 1.09 |

### openai/gpt-oss-120b

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 44 | 30–60 | Sí | 4.31 |
| Short/Informal | 39 | 30–60 | Sí | 3.40 |
| Long/Formal | 154 | 140–200 | Sí | 4.96 |
| Long/Informal | 178 | 140–200 | Sí | 4.70 |

### openai/gpt-oss-120b-Ultra

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 43 | 30–60 | Sí | 1.85 |
| Short/Informal | 41 | 30–60 | Sí | 2.65 |
| Long/Formal | 0 | 140–200 | No | 2.06 |
| Long/Informal | 0 | 140–200 | No | 2.26 |

### openai/gpt-oss-20b

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 43 | 30–60 | Sí | 1.30 |
| Short/Informal | 36 | 30–60 | Sí | 1.26 |
| Long/Formal | 133 | 140–200 | No | 4.28 |
| Long/Informal | 107 | 140–200 | No | 2.02 |

### tencent/Hy4

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 46 | 30–60 | Sí | 2.05 |
| Short/Informal | 48 | 30–60 | Sí | 2.07 |
| Long/Formal | 158 | 140–200 | Sí | 3.88 |
| Long/Informal | 162 | 140–200 | Sí | 4.78 |

### tencent/Hy4-flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 31 | 30–60 | Sí | 1.36 |
| Short/Informal | 43 | 30–60 | Sí | 1.51 |
| Long/Formal | 111 | 140–200 | No | 2.83 |
| Long/Informal | 122 | 140–200 | No | 3.01 |

### thinkingmachines/Inkling-2-Mini

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 64 | 30–60 | No | 1.21 |
| Short/Informal | 49 | 30–60 | Sí | 1.15 |
| Long/Formal | 143 | 140–200 | Sí | 1.42 |
| Long/Informal | 66 | 140–200 | No | 1.51 |

### thinkingmachines/Inkling-2-Small

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 48 | 30–60 | Sí | 2.18 |
| Short/Informal | 52 | 30–60 | Sí | 2.86 |
| Long/Formal | 148 | 140–200 | Sí | 2.27 |
| Long/Informal | 0 | 140–200 | No | 3.09 |

### thinkingmachines/Inkling-Small

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 42 | 30–60 | Sí | 0.88 |
| Short/Informal | 36 | 30–60 | Sí | 0.87 |
| Long/Formal | 140 | 140–200 | Sí | 1.43 |
| Long/Informal | 83 | 140–200 | No | 1.15 |

### zai-org/GLM-4.6

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 29 | 30–60 | No | 1.51 |
| Short/Informal | 32 | 30–60 | Sí | 2.00 |
| Long/Formal | 110 | 140–200 | No | 4.82 |
| Long/Informal | 133 | 140–200 | No | 6.25 |

### zai-org/GLM-4.7

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 41 | 30–60 | Sí | 2.17 |
| Short/Informal | 34 | 30–60 | Sí | 1.26 |
| Long/Formal | 135 | 140–200 | No | 2.27 |
| Long/Informal | 122 | 140–200 | No | 2.79 |

### zai-org/GLM-5.2

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 48 | 30–60 | Sí | 2.82 |
| Short/Informal | 46 | 30–60 | Sí | 2.30 |
| Long/Formal | 180 | 140–200 | Sí | 11.58 |
| Long/Informal | 173 | 140–200 | Sí | 12.20 |

### zai-org/GLM-5.3

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 252 | 30–60 | No | 3.78 |
| Short/Informal | 220 | 30–60 | No | 3.25 |
| Long/Formal | 345 | 140–200 | No | 4.49 |
| Long/Informal | 345 | 140–200 | No | 3.80 |

### zai-org/GLM-5.3-Flash

| Combo | Palabras | Esperado | Cumple | Latencia (s) |
| --- | --- | --- | --- | --- |
| Short/Formal | 52 | 30–60 | Sí | 1.48 |
| Short/Informal | 38 | 30–60 | Sí | 1.16 |
| Long/Formal | 177 | 140–200 | Sí | 2.86 |
| Long/Informal | 165 | 140–200 | Sí | 2.78 |
