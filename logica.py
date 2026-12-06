def comportamiento_nivel(nivel, es_correcta):
    """Sube o baja la dificultad (entre 1 y 5)."""
    if es_correcta:
        nivel = nivel + 1
    else:
        nivel = nivel - 1

    if nivel > 5:
        nivel = 5
    elif nivel < 1:
        nivel = 1
    return nivel


def clasificar(aciertos):
    """Devuelve la clasificación final según los aciertos."""
    if aciertos >= 5:
        return "Avanzado"
    elif aciertos >= 3:
        return "Intermedio"
    else:
        return "Básico"