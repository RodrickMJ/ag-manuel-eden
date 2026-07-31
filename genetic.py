"""
===============================================================================
MÓDULO COMPATIBLE DE ALGORITMO GENÉTICO - LEGO-GENOPT
===============================================================================
Este módulo re-exporta de la arquitectura modular en español 'aplicacion.genetica':
  - aplicacion.genetica.seleccion -> seleccion_torneo
  - aplicacion.genetica.cruce -> cruce
  - aplicacion.genetica.mutacion -> mutar
  - aplicacion.genetica.motor -> ejecutar_ag
===============================================================================
"""

from aplicacion.genetica.seleccion import seleccion_torneo
from aplicacion.genetica.cruce import cruce
from aplicacion.genetica.mutacion import mutar
from aplicacion.genetica.motor import ejecutar_ag

__all__ = [
    'seleccion_torneo',
    'cruce',
    'mutar',
    'ejecutar_ag'
]
