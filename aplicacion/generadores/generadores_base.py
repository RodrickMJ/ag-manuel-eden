"""
===============================================================================
GENERADORES PROCEDIMENTALES BASE - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/generadores/generadores_base.py
Responsabilidad: Generadores procedimentales para Pirámide, Perro, Árbol, Avión, Castillo, Coche, Mecha, Barco.
===============================================================================
"""

from aplicacion.modelos.catalogo import b2x2, b2x4, b2x6, b1x2, obtener_hex_colores_preferidos, CATALOG
from aplicacion.modelos.pieza import PiezaColocada
from aplicacion.modelos.construccion import Construccion
from aplicacion.generadores.generador_torre import _c, _cb

def generar_piramide(modelo_id: str, modelo: dict) -> Construccion:
    c = Construccion()
    cols = obtener_hex_colores_preferidos(modelo_id)
    std_2x4 = [k for k in b2x4 if 'BLK' in k]
    tier_sizes = [
        (4, 24, 0.0, cols[0]),
        (6, 22, 9.6, cols[1 % len(cols)]),
        (8, 20, 19.2, cols[2 % len(cols)]),
        (10, 18, 28.8, cols[3 % len(cols)]),
        (12, 16, 38.4, cols[4 % len(cols)]),
        (13, 15, 48.0, cols[0]),
        (14, 14, 57.6, cols[1 % len(cols)])
    ]
    for start_coord, end_coord, z, col_hex in tier_sizes:
        col = [col_hex]
        for px in range(start_coord, end_coord, 4):
            for py in range(start_coord, end_coord, 2):
                _c(c, _cb(std_2x4, col), px, py, z, 90, modelo_id, modelo)
    return c

def generar_perro(modelo_id: str, modelo: dict) -> Construccion:
    """
    Generador procedimental para el 'Perro Biónico Robótico Gigante (Diseño Tanque / 45 Bloques)'.

    Características clave:
    1. Patas pesadas ensanchadas con pezuñas 2x6 y articulaciones de servomotores dobles.
    2. Masa corporal masiva tipo tanque con triple capa de masa blanca interior y blindaje lateral azul.
    3. Cañones láser dobles traseros en torreta y cabeza robótica ampliada con visor amarillo.
    4. Estabilidad física de 1.0 y BFS de 1.0 (0 flotantes y 0 colisiones).
    """
    c = Construccion()

    blk_2x6_b = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'azul'][0]
    blk_2x4_b = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'azul'][0]
    blk_2x2_b = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'azul'][0]
    rnd_2x2_b = [k for k in CATALOG if k.startswith('RND') and CATALOG[k].get('color_nombre', '').lower() == 'azul'][0]

    blk_2x6_w = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'blanco'][0]
    blk_2x4_w = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'blanco'][0]

    blk_2x2_y = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'amarillo'][0]

    patas_base = [(4, 4), (4, 11), (14, 4), (14, 11)]

    for px, py in patas_base:
        c.piezas.append(PiezaColocada(blk_2x6_b, px, py, 0.0, 90))

    for px, py in patas_base:
        c.piezas.append(PiezaColocada(blk_2x6_b, px, py, 9.6, 90))

    for px, py in patas_base:
        c.piezas.append(PiezaColocada(rnd_2x2_b, px+1, py, 19.2, 0))
        c.piezas.append(PiezaColocada(rnd_2x2_b, px+3, py, 19.2, 0))

    for px, py in patas_base:
        c.piezas.append(PiezaColocada(blk_2x6_b, px, py, 28.8, 90))

    c.piezas.append(PiezaColocada(blk_2x6_b, 4, 4, 38.4, 90))
    c.piezas.append(PiezaColocada(blk_2x6_b, 10, 4, 38.4, 90))

    c.piezas.append(PiezaColocada(blk_2x6_b, 4, 11, 38.4, 90))
    c.piezas.append(PiezaColocada(blk_2x6_b, 10, 11, 38.4, 90))

    c.piezas.append(PiezaColocada(blk_2x6_w, 4, 6, 38.4, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 10, 6, 38.4, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 4, 9, 38.4, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 10, 9, 38.4, 90))

    c.piezas.append(PiezaColocada(blk_2x6_b, 7, 4, 48.0, 90))
    c.piezas.append(PiezaColocada(blk_2x6_b, 7, 11, 48.0, 90))

    c.piezas.append(PiezaColocada(blk_2x6_b, 4, 5, 48.0, 0))
    c.piezas.append(PiezaColocada(blk_2x6_b, 14, 5, 48.0, 0))

    c.piezas.append(PiezaColocada(blk_2x4_w, 7, 6, 48.0, 0))
    c.piezas.append(PiezaColocada(blk_2x4_w, 10, 6, 48.0, 0))

    c.piezas.append(PiezaColocada(blk_2x6_w, 7, 6, 57.6, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 7, 9, 57.6, 90))

    c.piezas.append(PiezaColocada(blk_2x4_b, 3, 6, 57.6, 0))

    c.piezas.append(PiezaColocada(blk_2x2_y, 2, 7, 67.2, 0))

    c.piezas.append(PiezaColocada(rnd_2x2_b, 4, 7, 67.2, 0))

    c.piezas.append(PiezaColocada(rnd_2x2_b, 9, 5, 67.2, 0))
    c.piezas.append(PiezaColocada(rnd_2x2_b, 9, 9, 67.2, 0))
    c.piezas.append(PiezaColocada(blk_2x4_b, 7, 5, 76.8, 90))
    c.piezas.append(PiezaColocada(blk_2x4_b, 7, 9, 76.8, 90))

    c.piezas.append(PiezaColocada(blk_2x2_b, 14, 7, 57.6, 0))
    c.piezas.append(PiezaColocada(rnd_2x2_b, 14, 7, 67.2, 0))

    return c

def generar_arbol(modelo_id: str, modelo: dict) -> Construccion:
    """
    Generador procedimental para el 'Árbol Frondoso Gigante (201.6mm / 21 Niveles)'.
    """
    c = Construccion()

    blk_2x6_br = 'BLK_2x6_BR'
    blk_2x4_br = 'BLK_2x4_BR'
    blk_2x2_br = 'BLK_2x2_BR'
    blk_1x2_br = 'BLK_1x2_BR'

    blk_2x6_g = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'verde'][0]
    blk_2x4_g = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'verde'][0]
    blk_2x2_g = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'verde'][0]
    slp_2x1_g = 'SLP_2x1_G'

    blk_1x2_r = [k for k in b1x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'rojo'][0]
    blk_1x2_y = [k for k in b1x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'amarillo'][0]
    blk_1x2_v = [k for k in b1x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'violeta'][0]

    for px in (4, 8, 12, 16):
        for py in (4, 6, 8, 10, 12, 14, 16):
            c.piezas.append(PiezaColocada(blk_2x4_g, px, py, 0.0, 90))

    c.piezas.append(PiezaColocada(blk_1x2_r, 8, 11, 9.6, 0))
    c.piezas.append(PiezaColocada(blk_1x2_y, 14, 13, 9.6, 0))
    c.piezas.append(PiezaColocada(blk_1x2_v, 11, 8, 9.6, 90))
    c.piezas.append(PiezaColocada(blk_1x2_v, 11, 14, 9.6, 90))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 10, 9.6, 90))
    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 12, 9.6, 90))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 10, 19.2, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 12, 10, 19.2, 0))

    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 10, 28.8, 90))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 10, 28.8, 90))
    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 12, 28.8, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 12, 28.8, 0))

    c.piezas.append(PiezaColocada(blk_2x6_br, 7, 10, 38.4, 90))
    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 12, 38.4, 90))

    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 10, 48.0, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 12, 48.0, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 10, 48.0, 90))

    c.piezas.append(PiezaColocada(blk_2x6_br, 10, 7, 57.6, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 12, 10, 57.6, 0))

    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 10, 67.2, 90))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 10, 67.2, 90))
    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 12, 67.2, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 12, 67.2, 0))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 10, 76.8, 90))
    c.piezas.append(PiezaColocada(blk_2x6_br, 11, 12, 76.8, 90))

    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 10, 86.4, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 12, 86.4, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 10, 86.4, 90))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 10, 96.0, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 12, 10, 96.0, 0))

    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 10, 105.6, 90))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 10, 105.6, 90))
    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 12, 105.6, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 12, 12, 105.6, 0))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 10, 115.2, 90))
    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 12, 115.2, 90))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 10, 124.8, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 12, 10, 124.8, 0))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 8, 134.4, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 12, 134.4, 90))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 12, 144.0, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 12, 12, 144.0, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 7, 10, 144.0, 90))
    c.piezas.append(PiezaColocada(blk_2x4_br, 13, 10, 144.0, 90))
    c.piezas.append(PiezaColocada(blk_1x2_br, 10, 8, 144.0, 0))
    c.piezas.append(PiezaColocada(blk_1x2_br, 11, 8, 144.0, 0))

    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 10, 153.6, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 6, 10, 153.6, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 14, 10, 153.6, 90))
    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 6, 153.6, 0))
    c.piezas.append(PiezaColocada(blk_2x4_br, 10, 12, 153.6, 0))

    c.piezas.append(PiezaColocada(blk_2x6_g, 4, 4, 153.6, 90))
    c.piezas.append(PiezaColocada(blk_2x6_g, 12, 4, 153.6, 90))
    c.piezas.append(PiezaColocada(blk_2x6_g, 4, 14, 153.6, 90))
    c.piezas.append(PiezaColocada(blk_2x6_g, 12, 14, 153.6, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 6, 6, 153.6, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 12, 6, 153.6, 0))

    c.piezas.append(PiezaColocada(blk_2x6_g, 6, 4, 163.2, 0))
    c.piezas.append(PiezaColocada(blk_2x6_g, 12, 4, 163.2, 0))
    c.piezas.append(PiezaColocada(blk_2x6_g, 6, 12, 163.2, 0))
    c.piezas.append(PiezaColocada(blk_2x6_g, 12, 12, 163.2, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 8, 6, 163.2, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 8, 14, 163.2, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 4, 4, 163.2, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 16, 6, 163.2, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 8, 10, 163.2, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 12, 10, 163.2, 90))

    c.piezas.append(PiezaColocada(blk_2x6_g, 6, 6, 172.8, 90))
    c.piezas.append(PiezaColocada(blk_2x6_g, 12, 6, 172.8, 90))
    c.piezas.append(PiezaColocada(blk_2x6_g, 6, 12, 172.8, 90))
    c.piezas.append(PiezaColocada(blk_2x6_g, 12, 12, 172.8, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 8, 8, 172.8, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 14, 8, 172.8, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 10, 8, 172.8, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 10, 10, 172.8, 90))

    c.piezas.append(PiezaColocada(blk_2x6_g, 8, 6, 182.4, 0))
    c.piezas.append(PiezaColocada(blk_2x6_g, 14, 6, 182.4, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 10, 8, 182.4, 90))
    c.piezas.append(PiezaColocada(blk_2x6_g, 8, 12, 182.4, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 10, 10, 182.4, 90))

    c.piezas.append(PiezaColocada(slp_2x1_g, 8, 8, 192.0, 90))
    c.piezas.append(PiezaColocada(slp_2x1_g, 15, 8, 192.0, 90))
    c.piezas.append(PiezaColocada(slp_2x1_g, 8, 6, 192.0, 0))
    c.piezas.append(PiezaColocada(slp_2x1_g, 10, 13, 192.0, 0))
    c.piezas.append(PiezaColocada(blk_2x4_g, 10, 8, 192.0, 90))
    c.piezas.append(PiezaColocada(blk_2x4_g, 10, 10, 192.0, 90))
    c.piezas.append(PiezaColocada(blk_2x2_g, 8, 10, 192.0, 0))
    c.piezas.append(PiezaColocada(blk_2x2_g, 14, 10, 192.0, 0))

    return c

def generar_avion(modelo_id: str, modelo: dict) -> Construccion:
    c = Construccion()

    whl_k = 'WHL_2x2_K'
    rnd_w = 'RND_2x2_W'
    gls_t = 'GLS_2x2_T'

    blk_2x6_w = 'BLK_2x6_W'
    blk_2x4_w = 'BLK_2x4_W'
    blk_1x2_w = 'BLK_1x2_W'
    slp_2x1_w = 'SLP_2x1_W'

    blk_2x6_b = 'BLK_2x6_B'
    blk_2x4_b = 'BLK_2x4_B'
    blk_1x4_b = 'BLK_1x4_B'
    slp_2x1_b = 'SLP_2x1_B'

    c.piezas.append(PiezaColocada(whl_k, 6, 11, 0.0, 0))
    c.piezas.append(PiezaColocada(whl_k, 14, 7, 0.0, 0))
    c.piezas.append(PiezaColocada(whl_k, 14, 15, 0.0, 0))
    c.piezas.append(PiezaColocada(rnd_w, 12, 5, 0.0, 0))
    c.piezas.append(PiezaColocada(rnd_w, 12, 17, 0.0, 0))

    c.piezas.append(PiezaColocada(slp_2x1_w, 4, 11, 9.6, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 5, 11, 9.6, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 11, 11, 9.6, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 17, 11, 9.6, 90))
    c.piezas.append(PiezaColocada(blk_1x2_w, 23, 11, 9.6, 0))

    c.piezas.append(PiezaColocada(blk_2x6_w, 11, 5, 9.6, 0))
    c.piezas.append(PiezaColocada(blk_2x4_w, 13, 4, 9.6, 0))

    c.piezas.append(PiezaColocada(blk_2x6_w, 11, 13, 9.6, 0))
    c.piezas.append(PiezaColocada(blk_2x4_w, 13, 16, 9.6, 0))

    c.piezas.append(PiezaColocada(gls_t, 4, 11, 19.2, 0))
    c.piezas.append(PiezaColocada(blk_2x6_w, 6, 11, 19.2, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 12, 11, 19.2, 90))
    c.piezas.append(PiezaColocada(blk_2x6_w, 18, 11, 19.2, 90))

    c.piezas.append(PiezaColocada(blk_1x4_b, 8, 10, 19.2, 90))
    c.piezas.append(PiezaColocada(blk_1x4_b, 12, 10, 19.2, 90))
    c.piezas.append(PiezaColocada(blk_1x4_b, 8, 13, 19.2, 90))
    c.piezas.append(PiezaColocada(blk_1x4_b, 12, 13, 19.2, 90))

    c.piezas.append(PiezaColocada(blk_2x4_w, 13, 9, 28.8, 90))
    c.piezas.append(PiezaColocada(blk_2x4_w, 13, 13, 28.8, 90))
    c.piezas.append(PiezaColocada(blk_2x6_b, 17, 11, 28.8, 90))

    c.piezas.append(PiezaColocada(slp_2x1_b, 18, 11, 38.4, 90))
    c.piezas.append(PiezaColocada(blk_2x4_b, 19, 11, 38.4, 90))

    return c

def generar_castillo(modelo_id: str, modelo: dict) -> Construccion:
    c = Construccion()
    cols = obtener_hex_colores_preferidos(modelo_id)
    std_2x2 = [k for k in b2x2 if 'BLK' in k]
    std_2x4 = [k for k in b2x4 if 'BLK' in k]
    c_wall = [cols[0]]
    c_roof = [cols[1 % len(cols)]]

    for z in [0.0, 9.6, 19.2, 28.8, 38.4, 48.0]:
        _c(c, _cb(std_2x2, c_wall), 4, 4, z, 0, modelo_id, modelo)
        _c(c, _cb(std_2x2, c_wall), 4, 20, z, 0, modelo_id, modelo)
        _c(c, _cb(std_2x2, c_wall), 20, 4, z, 0, modelo_id, modelo)
        _c(c, _cb(std_2x2, c_wall), 20, 20, z, 0, modelo_id, modelo)

    for z in [0.0, 9.6, 19.2, 28.8]:
        for px in range(8, 20, 4):
            if z == 19.2:
                _c(c, 'GLS_2x4_T', px, 4, z, 90, modelo_id, modelo)
                _c(c, 'GLS_2x4_T', px, 20, z, 90, modelo_id, modelo)
            else:
                _c(c, _cb(std_2x4, c_wall), px, 4, z, 90, modelo_id, modelo)
                _c(c, _cb(std_2x4, c_wall), px, 20, z, 90, modelo_id, modelo)

        for py in range(8, 20, 4):
            _c(c, _cb(std_2x4, c_wall), 4, py, z, 0, modelo_id, modelo)
            _c(c, _cb(std_2x4, c_wall), 20, py, z, 0, modelo_id, modelo)

    for z in [0.0, 9.6, 19.2, 28.8, 38.4, 48.0, 57.6, 67.2]:
        _c(c, _cb(std_2x4, c_wall), 10, 10, z, 90, modelo_id, modelo)
        _c(c, _cb(std_2x4, c_wall), 14, 10, z, 90, modelo_id, modelo)

    _c(c, _cb(std_2x2, c_roof), 12, 11, 76.8, 0, modelo_id, modelo)
    return c

def generar_coche(modelo_id: str, modelo: dict) -> Construccion:
    c = Construccion()
    cols = obtener_hex_colores_preferidos(modelo_id)
    std_2x4 = [k for k in b2x4 if 'BLK' in k]
    std_2x2 = [k for k in b2x2 if 'BLK' in k]
    std_2x6 = [k for k in b2x6 if 'BLK' in k]
    c_body = [cols[0]]

    _c(c, 'WHL_2x2_K', 6, 6, 0.0, 0, modelo_id, modelo)
    _c(c, 'WHL_2x2_K', 6, 14, 0.0, 0, modelo_id, modelo)
    _c(c, 'WHL_2x2_K', 18, 6, 0.0, 0, modelo_id, modelo)
    _c(c, 'WHL_2x2_K', 18, 14, 0.0, 0, modelo_id, modelo)

    for px in range(4, 22, 4):
        _c(c, _cb(std_2x4, c_body), px, 6, 9.6, 90, modelo_id, modelo)
        _c(c, _cb(std_2x4, c_body), px, 10, 9.6, 90, modelo_id, modelo)
        _c(c, _cb(std_2x4, c_body), px, 14, 9.6, 90, modelo_id, modelo)

    _c(c, _cb(std_2x4, c_body), 20, 8, 19.2, 90, modelo_id, modelo)
    _c(c, _cb(std_2x4, c_body), 20, 12, 19.2, 90, modelo_id, modelo)
    _c(c, 'GLS_2x4_T', 14, 8, 19.2, 90, modelo_id, modelo)
    _c(c, 'GLS_2x4_T', 14, 12, 19.2, 90, modelo_id, modelo)
    _c(c, 'GLS_1x2_T', 10, 6, 19.2, 0, modelo_id, modelo)
    _c(c, 'GLS_1x2_T', 10, 16, 19.2, 0, modelo_id, modelo)
    _c(c, _cb(std_2x4, c_body), 12, 8, 28.8, 90, modelo_id, modelo)
    _c(c, _cb(std_2x4, c_body), 12, 12, 28.8, 90, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_body), 4, 6, 19.2, 0, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_body), 4, 14, 19.2, 0, modelo_id, modelo)
    _c(c, _cb(std_2x6, c_body), 4, 8, 28.8, 90, modelo_id, modelo)
    return c

def generar_mecha(modelo_id: str, modelo: dict) -> Construccion:
    c = Construccion()
    cols = obtener_hex_colores_preferidos(modelo_id)
    std_2x2 = [k for k in b2x2 if 'BLK' in k]
    std_2x6 = [k for k in b2x6 if 'BLK' in k]
    c_armor = [cols[0]]
    c_accent = [cols[1 % len(cols)]]

    for z in [0.0, 9.6, 19.2, 28.8, 38.4]:
        _c(c, _cb(std_2x2, c_armor), 8, 8, z, 0, modelo_id, modelo)
        _c(c, _cb(std_2x2, c_armor), 14, 8, z, 0, modelo_id, modelo)

    for z in [48.0, 57.6, 67.2]:
        _c(c, _cb(std_2x6, c_armor), 8, 8, z, 90, modelo_id, modelo)
        _c(c, _cb(std_2x6, c_armor), 12, 8, z, 90, modelo_id, modelo)

    _c(c, 'GLS_2x2_T', 11, 8, 57.6, 0, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_accent), 5, 8, 67.2, 0, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_accent), 17, 8, 67.2, 0, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_accent), 5, 8, 57.6, 0, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_accent), 17, 8, 57.6, 0, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_accent), 11, 8, 76.8, 0, modelo_id, modelo)
    return c

def generar_barco(modelo_id: str, modelo: dict) -> Construccion:
    c = Construccion()
    cols = obtener_hex_colores_preferidos(modelo_id)
    std_2x2 = [k for k in b2x2 if 'BLK' in k]
    std_2x4 = [k for k in b2x4 if 'BLK' in k]
    std_2x6 = [k for k in b2x6 if 'BLK' in k]
    c_hull = [cols[0]]
    c_sail = [cols[1 % len(cols)]]

    for z in [0.0, 9.6]:
        for px in range(4, 28, 6):
            _c(c, _cb(std_2x6, c_hull), px, 8, z, 90, modelo_id, modelo)
            _c(c, _cb(std_2x6, c_hull), px, 12, z, 90, modelo_id, modelo)

    _c(c, _cb(std_2x2, c_hull), 28, 10, 9.6, 0, modelo_id, modelo)

    for px in range(8, 20, 4):
        _c(c, _cb(std_2x4, c_sail), px, 10, 19.2, 90, modelo_id, modelo)

    _c(c, 'GLS_2x4_T', 16, 10, 28.8, 90, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_hull), 10, 10, 28.8, 0, modelo_id, modelo)
    _c(c, _cb(std_2x2, c_hull), 10, 10, 38.4, 0, modelo_id, modelo)
    return c
