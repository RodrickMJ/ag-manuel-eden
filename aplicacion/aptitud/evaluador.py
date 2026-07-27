"""
===============================================================================
EVALUADOR PRINCIPAL DE APTITUD MULTIOBJETIVO - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/aptitud/evaluador.py
Responsabilidad:
  - Integra las 4 sub-métricas (Estabilidad, Costo, Estética y Similitud de Forma).
  - Evalúa F(C) = 0.50 * S_voxel + 0.25 * R - 0.05 * C_norm + 0.20 * E.
===============================================================================
"""

from aplicacion.aptitud.estabilidad import calcular_estabilidad
from aplicacion.aptitud.costo import calcular_costo
from aplicacion.aptitud.estetica import calcular_estetica
from aplicacion.aptitud.similitud_forma import obtener_target_voxels, calcular_similitud_forma

def evaluar_fitness(c, modelo_id: str) -> float:
    """Evaluador principal de aptitud multiobjetivo."""
    R = calcular_estabilidad(c, modelo_id)
    C = calcular_costo(c, modelo_id)
    E = calcular_estetica(c, modelo_id)
    
    target_voxels = obtener_target_voxels(modelo_id)
    S = calcular_similitud_forma(c, target_voxels)
    
    F = 0.5 * S + 0.25 * R - 0.05 * C + 0.2 * E
    F = max(0.0, F)
    
    c.fitness = round(F, 4)
    c.fitness_detalle = {
        'estabilidad': R,
        'costo': C,
        'eficiencia': round(1.0 - C, 4),
        'estetica': E,
        'forma': S,
        'total': c.fitness,
        'estabilidad_detalles': getattr(c, 'estabilidad_detalles', {}),
        'estetica_detalles': getattr(c, 'estetica_detalles', {}),
        'es_valida': getattr(c, 'estabilidad_detalles', {}).get('es_valida', c.es_valida())
    }
    return c.fitness
