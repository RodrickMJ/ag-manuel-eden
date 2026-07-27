"""
===============================================================================
GENERADOR PROCEDIMENTAL DE LA TORRE RASCACIELOS (EMPIRE STATE / CHRYSLER) - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/generadores/generador_torre.py
Responsabilidad:
  - Generador procedimental de la Torre Alta tipo Rascacielos Art Déco.
  - Plinto base de 12x12 (4 capas) -> Fuste vertical esbelto de 8x8 (20 capas de gran altura) -> Rejilla superior (4x4) -> Cuello (2x2) -> 4 Cilindros cónicos -> 1 Cono en la aguja.
  - Fachada exterior con ventanales de cristal translúcido (GLS_2x4_T) e interior 100% sólido y repleto.
===============================================================================
"""

import random
from aplicacion.modelos.catalogo import CATALOG, MODELOS_OBJETIVO, b2x4, b2x2, b1x1
from aplicacion.modelos.pieza import PiezaColocada
from aplicacion.modelos.construccion import Construccion

MODELOS_OBJETIVO['OBJ_TORRE']['colores_preferidos'] = ['blanco', 'celeste', 'azul']

def _c(c, pid, x, y, z, ori, modelo_id=None, modelo=None):
    p = PiezaColocada(pieza_id=pid, x=x, y=y, z=z, orientacion=ori)
    c.piezas.append(p)

def _cb(shape_list, hex_colors):
    valid = [p for p in shape_list if CATALOG[p].get('color', '').upper() in [hx.upper() for hx in hex_colors]]
    return random.choice(valid) if valid else random.choice(shape_list)

def generar_torre(modelo_id: str, modelo: dict) -> Construccion:
    """Generador Procedimental de la Torre Alta Rascacielos (Empire State / Chrysler)."""
    c = Construccion()

    std_2x4_w = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color') == '#ffffff'][0]
    std_2x4_b = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color') == '#006db7'][0]
    celeste_keys = [k for k in b2x4 if 'BLK' in k and CATALOG[k].get('color_nombre', '').lower() in ('celeste', 'cian')]
    std_2x4_c = celeste_keys[0] if celeste_keys else std_2x4_w
    gls_2x4 = [k for k in b2x4 if 'GLS' in k][0] if any('GLS' in k for k in b2x4) else std_2x4_c

    std_2x2_w = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color') == '#ffffff'][0]
    std_2x2_b = [k for k in b2x2 if 'BLK' in k and CATALOG[k].get('color') == '#006db7'][0]

    rnd_2x2_list = [k for k in b2x2 if 'RND' in k]
    rnd_2x2_b = rnd_2x2_list[0] if rnd_2x2_list else std_2x2_b

    con_1x1_list = [k for k in b1x1 if 'CON' in k]
    con_1x1_b = con_1x1_list[0] if con_1x1_list else std_2x2_b

    # --- TIER 1: Plinto Base Ancho (12x12 studs, z=0..3 -> 4 capas) ---
    for level in range(4):
        z = level * 9.6
        if level % 2 == 0:
            for x in (10, 12, 14, 16, 18, 20):
                for y in (10, 14, 18):
                    c.piezas.append(PiezaColocada(std_2x4_w, x, y, z, 0))
        else:
            for x in (10, 14, 18):
                for y in (10, 12, 14, 16, 18, 20):
                    c.piezas.append(PiezaColocada(std_2x4_w, x, y, z, 90))

    # --- TIER 2: FUSTE PRINCIPAL VERTICAL DE RASCACIELOS (8x8 studs, z=4..23 -> 20 capas) ---
    for level in range(4, 24):
        z = level * 9.6
        if level % 2 == 0:
            for x in (12, 14, 16, 18):
                for y in (12, 16):
                    # Ventanales de cristal translúcido en fachadas exteriores
                    if x in (12, 18) and level % 3 == 0:
                        pid = gls_2x4
                    elif level % 2 == 0:
                        pid = std_2x4_w
                    else:
                        pid = std_2x4_c
                    c.piezas.append(PiezaColocada(pid, x, y, z, 0))
        else:
            for x in (12, 16):
                for y in (12, 14, 16, 18):
                    if y in (12, 18) and level % 3 == 0:
                        pid = gls_2x4
                    elif level % 2 == 0:
                        pid = std_2x4_w
                    else:
                        pid = std_2x4_c
                    c.piezas.append(PiezaColocada(pid, x, y, z, 90))

    # --- TIER 3: Escalonamiento Superior (4x4 studs, z=24..27 -> 4 capas) ---
    for level in range(24, 28):
        z = level * 9.6
        if level % 2 == 0:
            for x in (14, 16):
                pid = gls_2x4 if level % 2 == 0 else std_2x4_b
                c.piezas.append(PiezaColocada(pid, x, 14, z, 0))
        else:
            for y in (14, 16):
                pid = gls_2x4 if level % 2 == 0 else std_2x4_b
                c.piezas.append(PiezaColocada(pid, 14, y, z, 90))

    # --- TIER 4: Cuello de Soporte (2x2 studs, z=28..30 -> 3 capas) ---
    for level in range(28, 31):
        z = level * 9.6
        c.piezas.append(PiezaColocada(std_2x2_w, 15, 15, z, 0))

    # --- TIER 5: 4 Cilindros pequeños en la Aguja (rnd_2x2, z=31..34 -> 4 capas) ---
    for level in range(31, 35):
        z = level * 9.6
        c.piezas.append(PiezaColocada(rnd_2x2_b, 15, 15, z, 0))

    # --- TIER 6: 1 Cono/Triángulo en la Punta (con_1x1, z=35) ---
    c.piezas.append(PiezaColocada(con_1x1_b, 15, 15, 35 * 9.6, 0))

    return c
