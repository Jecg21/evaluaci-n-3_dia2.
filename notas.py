"""Módulo para la gestión y cálculo de calificaciones académicas."""

import os
from dotenv import load_dotenv

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Sistema de Notas")
VERSION = os.getenv("VERSION", "1.0.0")
MAX_NOTA = float(os.getenv("MAX_NOTA", "5.0"))
MIN_APROBACION = float(os.getenv("MIN_APROBACION", "3.0"))


def calcular_promedio(notas: list) -> float:
    """Calcula el promedio aritmético de una lista de notas recibida.

    Args:
        notas (list): Lista de números flotantes con las notas.

    Returns:
        float: El promedio calculado. Retorna 0.0 si la lista está vacía.
    """
    if not notas:
        return 0.0
    return sum(notas) / len(notas)


def clasificar_nota(nota: float) -> str:
    """Clasifica una nota dentro de una categoría de rendimiento cualitativa.

    Args:
        nota (float): Calificación numérica a evaluar.

    Returns:
        str: Categoría correspondiente ('Excelente', 'Bueno', 'Aceptable',
             'Insuficiente').
    """
    if nota >= 4.5:
        return "Excelente"
    if nota >= 4.0:
        return "Bueno"
    if nota >= MIN_APROBACION:
        return "Aceptable"
    return "Insuficiente"


def esta_aprobado(nota: float) -> bool:
    """Determina si una calificación es suficiente para aprobar la materia.

    Args:
        nota (float): Calificación numérica a evaluar.

    Returns:
        bool: True si es igual o superior al mínimo de aprobación,
              False en caso contrario.
    """
    return nota >= MIN_APROBACION

def reporte(notas: list) -> dict:
    """Genera un reporte estadístico completo procesando una lista de notas.

    Reutiliza internamente las funciones calcular_promedio y clasificar_nota.

    Args:
        notas (list): Lista de números flotantes con las notas.

    Returns:
        dict: Diccionario estructurado con el promedio, la clasificación,
              el número de aprobados y el número de reprobados.
    """
    promedio = calcular_promedio(notas)
    aprobados = sum(1 for n in notas if esta_aprobado(n))
    reprobados = len(notas) - aprobados

    return {
        "promedio": round(promedio, 2),
        "clasificacion": clasificar_nota(promedio),
        "aprobados": aprobados,
        "reprobados": reprobados,
    }
if __name__ == "__main__":
    print(f"--- {APP_NAME} v{VERSION} ---")

    # Prueba rápida local
    notas_prueba = [4.0, 3.5, 4.8, 2.5]
    prom = calcular_promedio(notas_prueba)

    print(f"Notas registradas: {notas_prueba}")
    print(f"Promedio final: {prom:.2f}")
    print(f"¿Aprobó el estudiante?: {esta_aprobado(prom)}")
    print(f"Clasificación de rendimiento: {clasificar_nota(prom)}")
