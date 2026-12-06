import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "pega_aqui_tu_clave_de_google_ai_studio":
    print("ERROR DE CONFIGURACIÓN: No se encontró GEMINI_API_KEY en el archivo .env")
    sys.exit(1)

cliente = genai.Client(api_key=api_key)

# Dos modelos gratuitos de Google AI Studio (principal y respaldo)
MODELOS_GRATUITOS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]


def _preguntar_a_ia(instruccion):
    """Intenta responder con el modelo principal; si falla o se satura, usa el segundo."""
    ultimo_error = None
    for modelo in MODELOS_GRATUITOS:
        try:
            respuesta = cliente.models.generate_content(
                model=modelo,
                contents=instruccion,
            )
            return respuesta.text.strip()
        except Exception as e:
            ultimo_error = e
            continue

    raise RuntimeError(f"Ningún modelo gratuito respondió. Detalle: {ultimo_error}")


def generar_pregunta(tema, nivel, historial_preguntas):
    evitar = ""
    if historial_preguntas:
        lista_previas = "\n- ".join(historial_preguntas)
        evitar = f"\nNo repitas ninguna de estas preguntas anteriores:\n- {lista_previas}"

    instruccion = (
        f"Genera UNA pregunta abierta y corta sobre '{tema}' con dificultad {nivel} "
        f"en una escala de 1 (muy fácil) a 5 (muy difícil). "
        f"Escribe solo la pregunta, en español.{evitar}"
    )
    return _preguntar_a_ia(instruccion)


def validar_respuesta(pregunta, respuesta_estudiante):
    if not respuesta_estudiante.strip():
        return False, "No escribiste ninguna respuesta."

    instruccion = (
        f"Pregunta: {pregunta}\n"
        f"Respuesta del estudiante: {respuesta_estudiante}\n"
        f"Evalúa si la respuesta es correcta en significado (validación semántica).\n"
        f"Responde estrictamente en este formato de una sola línea:\n"
        f"CORRECTA | Breve explicación de 1 frase\n"
        f"o\n"
        f"INCORRECTA | Breve explicación de cuál era la respuesta correcta en 1 frase"
    )
    resultado = _preguntar_a_ia(instruccion)

    if "|" in resultado:
        estado, explicacion = resultado.split("|", 1)
        es_correcta = estado.strip().upper().startswith("CORRECTA")
        return es_correcta, explicacion.strip()

    es_correcta = resultado.upper().startswith("CORRECTA")
    return es_correcta, resultado