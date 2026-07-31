"""
===============================================================================
MÓDULO COMPATIBLE DE MODELOS Y CATÁLOGO LEGO - LEGO-GENOPT
===============================================================================
Este módulo re-exporta de la arquitectura modular en español 'aplicacion.modelos.*':
  - PiezaColocada
  - Construccion
  - CATALOG, MODELOS_OBJETIVO, PARAM_AG, PARAM_ESTABILIDAD, STUD_SIZE, COLOR_MAP
===============================================================================
"""

from aplicacion.modelos.catalogo import (
    CATALOG, MODELOS_OBJETIVO, PARAM_AG, PARAM_ESTABILIDAD, STUD_SIZE, COLOR_MAP,
    b2x2, b2x4, b2x6, b1x4, b1x2, b1x1, obtener_hex_colores_preferidos
)
from aplicacion.modelos.pieza import PiezaColocada
from aplicacion.modelos.construccion import Construccion
from aplicacion.generadores.registro import generar_construccion_obj, generar_construccion

__all__ = [
    'CATALOG', 'MODELOS_OBJETIVO', 'PARAM_AG', 'PARAM_ESTABILIDAD', 'STUD_SIZE', 'COLOR_MAP',
    'b2x2', 'b2x4', 'b2x6', 'b1x4', 'b1x2', 'b1x1', 'obtener_hex_colores_preferidos',
    'PiezaColocada', 'Construccion', 'generar_construccion_obj', 'generar_construccion'
]
