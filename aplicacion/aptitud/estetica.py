"""
===============================================================================
CÁLCULO DE ESTÉTICA VISUAL Y COMPACTACIÓN - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/aptitud/estetica.py
Responsabilidad:
  - Simetría especular horizontal respecto al eje central X = 15.0 studs.
  - Compactación espacial: Volumen neto de piezas V_piezas / V_caja contenedor.
===============================================================================
"""

def calcular_estetica(c, modelo_id: str) -> float:
    """Calcula la puntuación de estética visual E [0.0, 1.0]."""
    if not c.piezas:
        return 0.0
    N = len(c.piezas)
    
    sum_diff = 0.0
    pieces_by_z = {}
    for p in c.piezas:
        key = round(p.z, 1)
        pieces_by_z.setdefault(key, []).append(p)
        
    for p in c.piezas:
        cx_i = p.x + p.ancho / 2.0
        cy_i = p.y + p.largo / 2.0
        cx_i_ref = 15.0 - cx_i
        
        min_d = 16.0
        same_z_pieces = pieces_by_z.get(round(p.z, 1), [])
        for q in same_z_pieces:
            cx_j = q.x + q.ancho / 2.0
            cy_j = q.y + q.largo / 2.0
            d = ((cx_i_ref - cx_j)**2 + (cy_i - cy_j)**2)**0.5
            if d < min_d:
                min_d = d
        sum_diff += min_d
        
    D_max = N * 16.0
    term1 = 1.0 - (sum_diff / D_max) if D_max > 0 else 1.0
    term1 = max(0.0, min(1.0, term1))
    
    v_piezas = 0.0
    for p in c.piezas:
        v_piezas += p.ancho * p.largo * (p.alto_mm / 9.6)
        
    x_min = min(p.x for p in c.piezas)
    x_max = max(p.x + p.ancho for p in c.piezas)
    y_min = min(p.y for p in c.piezas)
    y_max = max(p.y + p.largo for p in c.piezas)
    z_min = min(p.z for p in c.piezas)
    z_max = max(p.z + p.alto_mm for p in c.piezas)
    
    width_x = max(1.0, float(x_max - x_min))
    length_y = max(1.0, float(y_max - y_min))
    height_z = max(1.0, float(z_max - z_min) / 9.6)
    
    v_caja = width_x * length_y * height_z
    term2 = v_piezas / v_caja if v_caja > 0 else 1.0
    term2 = max(0.0, min(1.0, term2))
    
    E = 0.5 * term1 + 0.5 * term2
    c.estetica_detalles = {
        'term1': round(term1, 4), 'term2': round(term2, 4),
        'v_piezas': round(v_piezas, 2), 'v_caja': round(v_caja, 2),
        'x_min': float(x_min), 'x_max': float(x_max),
        'y_min': float(y_min), 'y_max': float(y_max),
        'z_min': float(z_min), 'z_max': float(z_max)
    }
    return round(min(1.0, max(0.0, E)), 4)
