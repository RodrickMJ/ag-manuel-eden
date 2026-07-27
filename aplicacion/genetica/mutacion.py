"""
===============================================================================
MUTACIÓN SEMÁNTICA - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/genetica/mutacion.py
Responsabilidad:
  - Mutaciones aleatorias (Mover, Reemplazar, Agregar, Eliminar).
  - Filtro estricto por paleta de color preferida del modelo objetivo.
===============================================================================
"""

import random
from aplicacion.modelos.catalogo import CATALOG, MODELOS_OBJETIVO, COLOR_MAP
from aplicacion.modelos.pieza import PiezaColocada
from aplicacion.modelos.construccion import Construccion

def mutar(c: Construccion, modelo_id: str, tasa: float=0.05) -> Construccion:
    """Operador de Mutación Semántica."""
    if random.random() > tasa:
        return c
    m = c.clone()
    tipo = random.choices(['mover', 'reemplazar', 'agregar', 'eliminar'], weights=[0.1, 0.5, 0.25, 0.15])[0]
    modelo = MODELOS_OBJETIVO[modelo_id]
    pref_colors = [COLOR_MAP.get(cl.lower(), cl.lower()) for cl in modelo['colores_preferidos']]
    if modelo_id == 'OBJ_TORRE':
        pref_colors = ['blanco', 'celeste', 'azul', 'transparente', 'cian']

    def _random_pref_color():
        if pref_colors:
            hex_cols = []
            for p in CATALOG.values():
                if p['color_nombre'].lower() in pref_colors and p['color'] not in hex_cols:
                    hex_cols.append(p['color'])
            if hex_cols:
                return random.choice(hex_cols)
        return "#ffffff"

    if tipo == 'reemplazar' and m.piezas:
        candidates = [i for i, p in enumerate(m.piezas) 
                      if not p.pieza_id.startswith('WHL_') 
                      and not p.pieza_id.startswith('GLS_') 
                      and p.z < 290.0]
        if candidates:
            idx = random.choice(candidates)
            p = m.piezas[idx]
            target_color = _random_pref_color()
            matching_ids = [k for k, v in CATALOG.items() 
                            if v['ancho_studs'] == p.info.get('ancho_studs', 2)
                            and v['largo_studs'] == p.info.get('largo_studs', 4)
                            and v.get('color') == target_color
                            and not k.startswith('WHL_')
                            and not k.startswith('GLS_')]
            if matching_ids:
                p.pieza_id = random.choice(matching_ids)

    elif tipo == 'mover' and m.piezas:
        candidates = [p for p in m.piezas if p.z < 290.0]
        if candidates:
            p = random.choice(candidates)
            dx = random.choice([-2, 2, 0])
            dy = random.choice([-2, 2, 0])
            p.x = max(0, min(30, p.x + dx))
            p.y = max(0, min(30, p.y + dy))

    elif tipo == 'agregar' and len(m.piezas) < 250:
        if m.piezas:
            ref = random.choice([p for p in m.piezas if p.z < 290.0] or m.piezas)
            z_new = ref.z + ref.alto_mm
            color_target = _random_pref_color()
            valid_ids = [k for k, v in CATALOG.items() if v.get('color') == color_target and not k.startswith('WHL_')]
            if not valid_ids:
                valid_ids = list(CATALOG.keys())
            pid = random.choice(valid_ids)
            nueva = PiezaColocada(pid, ref.x, ref.y, z_new, 0)
            m.piezas.append(nueva)

    elif tipo == 'eliminar' and len(m.piezas) > 15:
        top_z = max(p.z for p in m.piezas)
        candidates = [i for i, p in enumerate(m.piezas) if p.z == top_z and p.z < 290.0]
        if candidates:
            idx = random.choice(candidates)
            m.piezas.pop(idx)

    m.podar()
    return m
