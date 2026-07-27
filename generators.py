"""
===============================================================================
MÓDULO COMPATIBLE DE GENERADORES PROCEDIMENTALES - LEGO-GENOPT
===============================================================================
Este módulo re-exporta de la arquitectura modular en español 'aplicacion.generadores':
  - generar_construccion_obj
  - generar_construccion
  - GENERADORES
===============================================================================
"""

from aplicacion.generadores.registro import (
    generar_construccion_obj,
    generar_construccion,
    GENERADORES
)

__all__ = [
    'generar_construccion_obj',
    'generar_construccion',
    'GENERADORES'
]
