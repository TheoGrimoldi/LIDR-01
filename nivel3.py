"""
LIDR - 01 | Nivel 3 (opcional): metadatos y calculo de costo.

Ademas de imprimir la respuesta, extraemos:
- tokens de entrada (input)
- tokens de salida (output)
- modelo utilizado
Y calculamos el costo estimado de la llamada con los precios de claude-haiku-4-5.
"""

import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

MODEL = "claude-haiku-4-5-20251001"

# Precios de claude-haiku-4-5 en USD por cada 1 millon de tokens.
# (Revisar https://docs.anthropic.com/en/docs/about-claude/models por si cambian.)
PRICE_INPUT = 1.00   # USD por 1M tokens de entrada
PRICE_OUTPUT = 5.00  # USD por 1M tokens de salida

SYSTEM_PROMPT = """Eres un consultor senior en estimacion de proyectos de software con 20 anios de experiencia.
Responde de forma directa y tecnica. Se conciso: maximo 200 palabras."""

response = client.messages.create(
    model=MODEL,
    max_tokens=500,
    system=SYSTEM_PROMPT,
    messages=[
        {
            "role": "user",
            "content": "Que factores debo considerar al estimar un proyecto de migracion de base de datos?",
        }
    ],
)

# 1) La respuesta del modelo
print(response.content[0].text)

# 2) Metadatos de la llamada
input_tokens = response.usage.input_tokens
output_tokens = response.usage.output_tokens

print("\n--- METADATOS ---")
print(f"Modelo utilizado: {response.model}")
print(f"Tokens de entrada: {input_tokens}")
print(f"Tokens de salida:  {output_tokens}")
print(f"Tokens totales:    {input_tokens + output_tokens}")

# 3) Calculo del costo estimado
costo_input = (input_tokens / 1_000_000) * PRICE_INPUT
costo_output = (output_tokens / 1_000_000) * PRICE_OUTPUT
costo_total = costo_input + costo_output

print("\n--- COSTO ESTIMADO ---")
print(f"Costo entrada: ${costo_input:.6f}")
print(f"Costo salida:  ${costo_output:.6f}")
print(f"Costo total:   ${costo_total:.6f}")
