"""
===============================================================================
MÓDULO COMPATIBLE DE PODA Y FÍSICA - LEGO-GENOPT
===============================================================================
Este módulo re-exporta de la arquitectura modular en español 'aplicacion.fisica.poda':
  - verificar_colisiones
  - verificar_flotantes_bfs
  - podar_construccion
===============================================================================
"""

from aplicacion.fisica.poda import (
    verificar_colisiones,
    verificar_flotantes_bfs,
    podar_construccion
)

__all__ = [
    'verificar_colisiones',
    'verificar_flotantes_bfs',
    'podar_construccion'
]
