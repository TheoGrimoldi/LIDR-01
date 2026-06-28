"""
LIDR - 01 | Nivel 1: Primera llamada a un LLM via API (Anthropic / Claude)

Objetivo: enviar un mensaje simple, recibir la respuesta e imprimirla.
Si ves la respuesta sin errores, el setup es correcto.
"""

import os
from dotenv import load_dotenv
from anthropic import Anthropic

# 1) Cargar las variables del archivo .env (entre ellas, ANTHROPIC_API_KEY)
load_dotenv()

# 2) Crear el cliente. Lee ANTHROPIC_API_KEY del entorno automaticamente.
client = Anthropic()

# 3) Hacer la llamada a la API
response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=500,
    messages=[
        {
            "role": "user",
            "content": "Que factores debo considerar al estimar un proyecto de migracion de base de datos?",
        }
    ],
)

# 4) Imprimir la respuesta del modelo
print(response.content[0].text)
