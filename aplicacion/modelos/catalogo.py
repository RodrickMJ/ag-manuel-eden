"""
===============================================================================
MÓDULO DE CATÁLOGO Y CONFIGURACIONES - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/modelos/catalogo.py
Responsabilidad: Carga del catálogo oficial de bloques, modelos y parámetros.
===============================================================================
"""

import json

with open('data/catalog.json', 'r', encoding='utf-8') as f:
    _RAW = json.load(f)

CATALOG = {p['id']: p for p in _RAW['catalogo_piezas']}
MODELOS_OBJETIVO = {m['id']: m for m in _RAW['modelos_objetivo']}
PARAM_AG = _RAW['parametros_algoritmo_genetico']
PARAM_ESTABILIDAD = _RAW['parametros_estabilidad']
STUD_SIZE = 8.0

b2x2 = [k for k, v in CATALOG.items() if v['ancho_studs'] == 2 and v['largo_studs'] == 2 and (v['tipo'] == 'bloque')]
b2x4 = [k for k, v in CATALOG.items() if (v['ancho_studs'] == 2 and v['largo_studs'] == 4 or (v['ancho_studs'] == 4 and v['largo_studs'] == 2)) and v['tipo'] == 'bloque']
b2x6 = [k for k, v in CATALOG.items() if (v['ancho_studs'] == 2 and v['largo_studs'] == 6 or (v['ancho_studs'] == 6 and v['largo_studs'] == 2)) and v['tipo'] == 'bloque']
b1x4 = [k for k, v in CATALOG.items() if (v['ancho_studs'] == 1 and v['largo_studs'] == 4 or (v['ancho_studs'] == 4 and v['largo_studs'] == 1)) and v['tipo'] == 'bloque']
b1x2 = [k for k, v in CATALOG.items() if (v['ancho_studs'] == 1 and v['largo_studs'] == 2 or (v['ancho_studs'] == 2 and v['largo_studs'] == 1)) and v['tipo'] == 'bloque']
b1x1 = [k for k, v in CATALOG.items() if v['ancho_studs'] == 1 and v['largo_studs'] == 1 and v['tipo'] == 'bloque']

COLOR_MAP = {
    "rojo": "rojo", "azul": "azul", "blanco": "blanco", "verde": "verde",
    "naranja": "naranja", "amarillo": "amarillo", "gris": "gris", "morado": "violeta",
    "negro": "gris oscuro", "transparente": "blanco", "verde oscuro": "verde oscuro",
    "azul marino": "azul marino", "gris oscuro": "gris oscuro", "rosa": "rosa",
    "cian": "cian", "violeta": "violeta", "magenta": "magenta", "lima": "lima", "marron": "marron"
}

def obtener_hex_colores_preferidos(modelo_id: str) -> list:
    modelo = MODELOS_OBJETIVO.get(modelo_id)
    if not modelo or 'colores_preferidos' not in modelo:
        return ['#e3000b']
    pref_colors = [COLOR_MAP.get(c.lower(), c.lower()) for c in modelo['colores_preferidos']]
    hex_cols = []
    for p in CATALOG.values():
        if p['color_nombre'].lower() in pref_colors and p['color'] not in hex_cols:
            hex_cols.append(p['color'])
    return hex_cols if hex_cols else ['#e3000b']
