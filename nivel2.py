"""
LIDR - 01 | Nivel 2: Mismo mensaje, pero con un system prompt que define un rol.

Comparar con el Nivel 1: el mensaje del usuario es identico.
Lo unico que cambia es el parametro `system`, que le da a Claude un rol experto.
Observa como cambian el tono, el nivel de detalle y la estructura de la respuesta.
"""

import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

# El SYSTEM PROMPT: define quien es el modelo y como debe comportarse.
SYSTEM_PROMPT = """Eres un consultor senior en estimacion de proyectos de software con 20 anios de experiencia.

Reglas:
- Responde de forma directa y tecnica, sin rodeos.
- Cuando des una estimacion, incluye siempre un rango (optimista / pesimista).
- Si te falta informacion para estimar, pregunta antes de suponer.
- Escribe en prosa, evita listas de bullets innecesarias.
- Se conciso: maximo 200 palabras."""

response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=500,
    system=SYSTEM_PROMPT,  # <-- LA UNICA DIFERENCIA con el Nivel 1
    messages=[
        {
            "role": "user",
            "content": "Que factores debo considerar al estimar un proyecto de migracion de base de datos?",
        }
    ],
)

print(response.content[0].text)
