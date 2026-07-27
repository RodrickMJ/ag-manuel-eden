"""
===============================================================================
SELECCIÓN POR TORNEO - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/genetica/seleccion.py
Responsabilidad: Muestra 'k' candidatos al azar y selecciona al de mayor fitness.
===============================================================================
"""

import random

def seleccion_torneo(poblacion: list, k: int=3):
    """Selección por Torneo."""
    candidatos = random.sample(poblacion, min(k, len(poblacion)))
    return max(candidatos, key=lambda c: c.fitness)
