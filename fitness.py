"""
===============================================================================
MÓDULO COMPATIBLE DE APTITUD Y EVALUACIÓN MULTIOBJETIVO - LEGO-GENOPT
===============================================================================
Este módulo re-exporta de la arquitectura modular en español 'aplicacion.aptitud':
  - aplicacion.aptitud.estabilidad -> calcular_estabilidad
  - aplicacion.aptitud.estetica -> calcular_estetica
  - aplicacion.aptitud.costo -> calcular_costo
  - aplicacion.aptitud.similitud_forma -> calcular_similitud_forma, obtener_voxels, obtener_target_voxels
  - aplicacion.aptitud.evaluador -> evaluar_fitness
===============================================================================
"""

from aplicacion.aptitud.estabilidad import calcular_estabilidad
from aplicacion.aptitud.estetica import calcular_estetica
from aplicacion.aptitud.costo import calcular_costo
from aplicacion.aptitud.similitud_forma import calcular_similitud_forma, obtener_voxels, obtener_target_voxels
from aplicacion.aptitud.evaluador import evaluar_fitness

__all__ = [
    'calcular_estabilidad',
    'calcular_estetica',
    'calcular_costo',
    'calcular_similitud_forma',
    'obtener_voxels',
    'obtener_target_voxels',
    'evaluar_fitness'
]
