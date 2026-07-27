"""
===============================================================================
CÁLCULO DE ESTABILIDAD FÍSICA Y CENTRO DE MASA - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/aptitud/estabilidad.py
Responsabilidad:
  - Resistencia por puntos de contacto (studs arriba y abajo): (1/N) * sum(c_i * r_i).
  - Equilibrio físico: Centro de masa CM vs Centroide del polígono de apoyo B.
  - Penalización por estructuras con piezas flotantes.
===============================================================================
"""

from aplicacion.modelos.catalogo import CATALOG

def calcular_estabilidad(c, modelo_id: str) -> float:
    """Calcula la estabilidad física R [0.0, 1.0]."""
    if not c.piezas:
        return 0.0
    N = len(c.piezas)
    
    pieces_by_z_top = {}
    for p in c.piezas:
        z_top = round(p.z + p.alto_mm, 1)
        pieces_by_z_top.setdefault(z_top, []).append(p)
        
    pieces_by_z_bottom = {}
    for p in c.piezas:
        z_bottom = round(p.z, 1)
        pieces_by_z_bottom.setdefault(z_bottom, []).append(p)
        
    sum_cr = 0.0
    for p in c.piezas:
        c_i = 0
        p_cells = p.cells_set
        
        z_top = round(p.z + p.alto_mm, 1)
        for q in pieces_by_z_bottom.get(z_top, []):
            if p_cells & q.cells_set:
                c_i += 1
                
        z_bottom = round(p.z, 1)
        for q in pieces_by_z_top.get(z_bottom, []):
            if p_cells & q.cells_set:
                c_i += 1
                
        r_i = CATALOG[p.pieza_id].get('resistencia', 1.0)
        sum_cr += c_i * r_i
        
    term1 = sum_cr / N
    
    total_mass = 0.0
    sum_mx = 0.0
    sum_my = 0.0
    for p in c.piezas:
        m_i = CATALOG[p.pieza_id].get('peso_g', 1.0)
        total_mass += m_i
        sum_mx += m_i * (p.x + p.ancho / 2.0)
        sum_my += m_i * (p.y + p.largo / 2.0)
        
    if total_mass == 0.0:
        return 0.0
        
    CM_x = sum_mx / total_mass
    CM_y = sum_my / total_mass
    
    base_piezas = [p for p in c.piezas if p.z == 0.0]
    if not base_piezas:
        return 0.0
        
    base_cells = set(cell for p in base_piezas for cell in p.cells)
    if not base_cells:
        return 0.0
        
    B_x = sum(cell[0] + 0.5 for cell in base_cells) / len(base_cells)
    B_y = sum(cell[1] + 0.5 for cell in base_cells) / len(base_cells)
    
    d_CM = ((CM_x - B_x)**2 + (CM_y - B_y)**2)**0.5
    
    bx_min = min(cell[0] for cell in base_cells)
    bx_max = max(cell[0] for cell in base_cells)
    by_min = min(cell[1] for cell in base_cells)
    by_max = max(cell[1] for cell in base_cells)
    
    d_max = max(bx_max - bx_min + 1, by_max - by_min + 1) / 2.0
    if d_max == 0.0:
        d_max = 0.5
        
    term2 = max(0.0, 1.0 - (d_CM / d_max))
    R = 0.5 * term1 + 0.5 * term2
    
    es_valida = c.es_valida()
    if not es_valida:
        R *= 0.3
        
    c.estabilidad_detalles = {
        'term1': round(term1, 4), 'term2': round(term2, 4),
        'CM_x': round(CM_x, 2), 'CM_y': round(CM_y, 2),
        'B_x': round(B_x, 2), 'B_y': round(B_y, 2),
        'd_CM': round(d_CM, 4), 'd_max': round(d_max, 4),
        'es_valida': es_valida
    }
    return round(min(1.0, max(0.0, R)), 4)
