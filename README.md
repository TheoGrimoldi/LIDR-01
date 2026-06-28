# LIDR - 01 | Mi primera llamada a un LLM vía API

Ejercicio del curso: integración real con un LLM (Anthropic / Claude) desde Python.
Enviar un mensaje, recibir la respuesta y observar cómo cambia el comportamiento del modelo.

## Niveles

- **Nivel 1** (`nivel1.py`) — Llamada básica: enviar un mensaje y recibir la respuesta.
- **Nivel 2** (`nivel2.py`) — Mismo mensaje, pero con un *system prompt* que define un rol experto.
- **Nivel 3** (`nivel3.py`) — Metadatos (tokens, modelo) y cálculo del costo de la llamada.

## Setup

```bash
# 1. Crear y activar el entorno virtual
py -m venv venv
.\venv\Scripts\Activate.ps1      # En Windows (PowerShell)

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar la API key
copy .env.example .env           # luego editar .env y pegar tu key real
```

El archivo `.env` contiene la API key y **no se sube a GitHub** (está en `.gitignore`).

## Ejecutar

```bash
python nivel1.py
python nivel2.py
python nivel3.py
```

## Observaciones: Nivel 1 vs Nivel 2

Con el mismo mensaje del usuario, agregar un *system prompt* con rol experto cambió:

| Aspecto | Nivel 1 (sin rol) | Nivel 2 (con rol experto) |
|---|---|---|
| Tono | Neutro, didáctico | Directo y técnico, de consultor |
| Estructura | Muchos bullets con títulos | Prosa con negritas puntuales |
| Detalle | Exhaustivo y genérico | Selectivo y accionable |
| Comportamiento | Responde y cierra | Pide datos antes de estimar (siguió las reglas del rol) |

**Conclusión:** el system prompt no solo cambia el texto, cambia el *comportamiento* del modelo.

## Nota sobre costos

Los tokens de salida son ~5x más caros que los de entrada. En una llamada típica de este
ejercicio, el grueso del costo viene de la respuesta generada, no del prompt enviado.

## Proveedor y modelo

- Proveedor: **Anthropic**
- Modelo: `claude-haiku-4-5-20251001`
- SDK: [anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
