"""
===============================================================================
REGISTRO Y FÁBRICA DE GENERADORES PROCEDIMENTALES - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/generadores/registro.py
Responsabilidad: Enrutamiento y fábrica de modelos procedimentales por ID.
===============================================================================
"""

from aplicacion.modelos.catalogo import MODELOS_OBJETIVO
from aplicacion.modelos.construccion import Construccion
from aplicacion.generadores.generador_torre import generar_torre
from aplicacion.generadores.generador_puente import generar_puente
from aplicacion.generadores.generador_piramide import generar_piramide
from aplicacion.generadores.generadores_base import (
    generar_perro, generar_arbol, generar_avion,
    generar_castillo, generar_coche, generar_mecha, generar_barco
)

GENERADORES = {
    'OBJ_TORRE': generar_torre,
    'OBJ_PUENTE': generar_puente,
    'OBJ_PIRAMIDE': generar_piramide,
    'OBJ_PERRO': generar_perro,
    'OBJ_ARBOL': generar_arbol,
    'OBJ_AVION': generar_avion,
    'OBJ_CASTILLO': generar_castillo,
    'OBJ_COCHE': generar_coche,
    'OBJ_MECHA': generar_mecha,
    'OBJ_BARCO': generar_barco
}

def generar_construccion_obj(modelo_id: str) -> Construccion:
    """Genera una instancia de Construccion procedimental basada en el modelo_id."""
    modelo = MODELOS_OBJETIVO.get(modelo_id)
    if not modelo:
        raise ValueError(f'Modelo {modelo_id} no existe')
    gen_func = GENERADORES.get(modelo_id)
    if not gen_func:
        return Construccion()
    return gen_func(modelo_id, modelo)

def generar_construccion(modelo_id: str) -> list:
    """Retorna la lista de diccionarios JSON de las piezas generadas."""
    c = generar_construccion_obj(modelo_id)
    return [p.to_dict() for p in c.piezas]
