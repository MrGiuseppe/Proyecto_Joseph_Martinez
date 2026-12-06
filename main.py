from logica import comportamiento_nivel, clasificar
from servicio_ia import generar_pregunta, validar_respuesta

TOTAL_PREGUNTAS = 5

print("=== AdaptaQuiz ===")
tema = input("¿Sobre qué tema quieres tu examen? ")

nivel = 2
preguntas_hechas = 0
aciertos = 0
historial_preguntas = []

while preguntas_hechas < TOTAL_PREGUNTAS:
    print("\nGenerando pregunta...")
    pregunta = generar_pregunta(tema, nivel, historial_preguntas)
    historial_preguntas.append(pregunta)

    print(f"Pregunta {preguntas_hechas + 1} (nivel {nivel}):")
    print(pregunta)
    respuesta = input("Tu respuesta: ")

    es_correcta, retroalimentacion = validar_respuesta(pregunta, respuesta)

    if es_correcta:
        print(f"¡Correcto! {retroalimentacion}")
        aciertos = aciertos + 1
    else:
        print(f"Incorrecto. {retroalimentacion}")

    nivel = comportamiento_nivel(nivel, es_correcta)
    preguntas_hechas = preguntas_hechas + 1

print("\n=== RESULTADO FINAL ===")
print(f"Aciertos: {aciertos} de {TOTAL_PREGUNTAS}")
print(f"Clasificación: {clasificar(aciertos)}")