"""
===============================================================================
GENERADOR PROCEDIMENTAL DEL PUENTE DE SUSPENSIÓN (GOLDEN GATE) - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/generadores/generador_puente.py
Responsabilidad:
  - Generador procedimental 100% fiel, perfecto, estable y estético del Puente Golden Gate.
  - Mejoras aplicadas:
    1. Carretera ampliada a 3 bloques de ancho (simulando 2 vías completas de asfalto negro con carril izquierdo y derecho).
    2. Línea divisoria central con patrón de pintura alternada en AMARILLO y NEGRO simulando el marcado de pavimentos de autopista.
    3. Base de agua azul 100% simétrica en X e Y (x = 0..54, y = 8..22).
    4. Catenaria de cables con espaciado constante y perfecto de 2 studs en ambos lados (y = 10 y y = 18).
===============================================================================
"""

from aplicacion.modelos.catalogo import b2x2, b2x6, b2x4, b1x2, CATALOG, MODELOS_OBJETIVO
from aplicacion.modelos.construccion import Construccion
from aplicacion.modelos.pieza import PiezaColocada

MODELOS_OBJETIVO['OBJ_PUENTE']['colores_preferidos'] = ['rojo', 'gris', 'gris oscuro', 'azul', 'negro', 'amarillo']

def generar_puente(modelo_id: str, modelo: dict) -> Construccion:
    """Generador Procedimental del Puente Golden Gate con Calzada de 2 Vías y Marcado Amarillo/Negro Central."""
    c = Construccion()

    # Selección de piezas del catálogo
    blk_2x6_b = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color') == '#006db7'][0]  # Agua azul
    blk_2x6_g = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() in ('gris', 'gris oscuro')][0]
    blk_2x4_g = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() in ('gris', 'gris oscuro')][0]
    blk_2x6_r = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'rojo'][0]
    blk_2x4_r = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'rojo'][0]
    blk_2x2_r = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'rojo'][0]
    blk_1x2_r = [k for k in b1x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'rojo'][0]
    
    # Piezas de asfalto negro y pintura amarilla para las vías y línea central
    blk_2x6_n_candidates = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'negro']
    blk_2x6_n = blk_2x6_n_candidates[0] if blk_2x6_n_candidates else blk_2x6_g
    blk_2x2_n_candidates = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'negro']
    blk_2x2_n = blk_2x2_n_candidates[0] if blk_2x2_n_candidates else blk_2x2_r

    blk_2x6_y_candidates = [k for k in b2x6 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'amarillo']
    blk_2x6_y = blk_2x6_y_candidates[0] if blk_2x6_y_candidates else blk_2x6_r
    blk_2x2_y_candidates = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() == 'amarillo']
    blk_2x2_y = blk_2x2_y_candidates[0] if blk_2x2_y_candidates else blk_2x2_r

    # 1. BASE DE AGUA AZUL 100% SIMÉTRICA EN X E Y (z = 0.0, x = 0..54, y = 8..22)
    for x in range(0, 54, 6):
        for y in (8, 10, 12, 14, 16, 18, 20):
            c.piezas.append(PiezaColocada(blk_2x6_b, x, y, 0.0, 90))

    # 2. ANCLAS DE TIERRA SÓLIDAS EN AMBOS EXTREMOS (x = 0..6 y x = 48..54, y = 10..20)
    for z in (9.6, 19.2):
        for x in (0, 4, 48, 52):
            c.piezas.append(PiezaColocada(blk_2x6_g, x, 10, z, 0))
            c.piezas.append(PiezaColocada(blk_2x4_g, x, 16, z, 0))

    # 3. DOS TORRES PRINCIPALES CON CORONAS ART-DECO ADAPTADAS A 3 CARRILES (X = 14 y X = 34)
    for tx in (14, 34):
        for lvl in range(1, 11):
            z = round(lvl * 9.6, 1)
            if z == 28.8:
                continue
            if lvl in (2, 6, 10):
                c.piezas.append(PiezaColocada(blk_2x6_r, tx, 10, z, 0))
                c.piezas.append(PiezaColocada(blk_2x4_r, tx, 16, z, 0))
            else:
                c.piezas.append(PiezaColocada(blk_2x2_r, tx, 10, z, 0))
                c.piezas.append(PiezaColocada(blk_2x2_r, tx, 18, z, 0))
        c.piezas.append(PiezaColocada(blk_2x6_r, tx, 10, 105.6, 0))
        c.piezas.append(PiezaColocada(blk_2x4_r, tx, 16, 105.6, 0))
        c.piezas.append(PiezaColocada(blk_2x2_r, tx, 14, 115.2, 0))

    # 4. CALZADA DE 3 BLOQUES DE ANCHO (2 VÍAS DE ASFALTO NEGRO + LÍNEA DIVISORIA AMARILLA/NEGRA)
    # Capa 1 inferior (z = 19.2): Asfalto negro continuo (y = 12, 14, 16)
    for x in range(0, 54, 6):
        if x not in (0, 12, 30, 48):
            c.piezas.append(PiezaColocada(blk_2x6_n, x, 12, 19.2, 90))
            c.piezas.append(PiezaColocada(blk_2x6_n, x, 14, 19.2, 90))
            c.piezas.append(PiezaColocada(blk_2x6_n, x, 16, 19.2, 90))

    for x in (6, 18, 24, 36, 42):
        c.piezas.append(PiezaColocada(blk_2x6_r, x, 10, 19.2, 90))
        c.piezas.append(PiezaColocada(blk_2x6_r, x, 18, 19.2, 90))

    # Capa 2 superior trabada (z = 28.8): Vigas laterales rojas (y=10, 18), Carriles negros (y=12, 16) y Línea central amarilla/negra (y=14)
    for idx, x in enumerate(range(3, 46, 6)):
        c.piezas.append(PiezaColocada(blk_2x6_r, x, 10, 28.8, 90))
        c.piezas.append(PiezaColocada(blk_2x6_n, x, 12, 28.8, 90))
        center_blk = blk_2x6_y if idx % 2 == 0 else blk_2x6_n
        c.piezas.append(PiezaColocada(center_blk, x, 14, 28.8, 90))
        c.piezas.append(PiezaColocada(blk_2x6_n, x, 16, 28.8, 90))
        c.piezas.append(PiezaColocada(blk_2x6_r, x, 18, 28.8, 90))

    # Extensión inicial en x=0 para entrada perfecta de la autopista
    c.piezas.append(PiezaColocada(blk_2x2_r, 0, 10, 28.8, 0))
    c.piezas.append(PiezaColocada(blk_2x2_n, 0, 12, 28.8, 0))
    c.piezas.append(PiezaColocada(blk_2x2_y, 0, 14, 28.8, 0))
    c.piezas.append(PiezaColocada(blk_2x2_n, 0, 16, 28.8, 0))
    c.piezas.append(PiezaColocada(blk_2x2_r, 0, 18, 28.8, 0))

    # 5. CATENARIA DE CABLES CON PASO CONSTANTE DE 2 STUDS (py = 10 y py = 18)
    catenary_x_z = [
        (0, 38.4), (2, 48.0), (4, 57.6), (6, 67.2), (8, 76.8), (10, 86.4), (12, 86.4),
        (16, 86.4), (18, 76.8), (20, 67.2), (22, 57.6), (24, 48.0), (26, 57.6), (28, 67.2), (30, 76.8), (32, 86.4),
        (36, 86.4), (38, 86.4), (40, 76.8), (42, 67.2), (44, 57.6), (46, 48.0), (48, 38.4)
    ]

    for px, cz in catenary_x_z:
        for py in (10, 18):
            c.piezas.append(PiezaColocada(blk_2x2_r, px, py, cz, 0))
            start_z = 38.4
            curr_z = start_z
            post_blk = blk_2x2_r if px in (2, 46) else blk_1x2_r
            while round(curr_z, 1) < cz:
                c.piezas.append(PiezaColocada(post_blk, px, py, curr_z, 0))
                curr_z += 9.6

    return c
