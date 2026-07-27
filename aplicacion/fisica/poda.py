"""
===============================================================================
MÓDULO DE FÍSICA Y PODA ESTRUCTURAL - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/fisica/poda.py
Responsabilidad:
  - Detección de colisiones 3D entre bloques.
  - Búsqueda en Anchura (BFS) para validación de soporte hacia el suelo.
  - Algoritmo de Poda (Pruning) para remover piezas flotantes.
===============================================================================
"""

def verificar_colisiones(piezas: list) -> bool:
    """Verifica si existen dos o más bloques solapados en el mismo espacio 3D."""
    sorted_piezas = sorted(piezas, key=lambda x: x.z)
    for i, p in enumerate(sorted_piezas):
        p_cells = p.cells_set
        for q in sorted_piezas[i+1:]:
            if q.z - p.z >= 9.5:
                break
            if p_cells & q.cells_set:
                return False
    return True

def verificar_flotantes_bfs(piezas: list) -> bool:
    """Algoritmo BFS desde el suelo (z=0.0) para validar gravedad y soporte continuo."""
    if not piezas:
        return True

    pieces_by_z = {}
    for p in piezas:
        key = round(p.z, 1)
        pieces_by_z.setdefault(key, []).append(p)
        
    supported = set()
    queue = []
    base_key = 0.0
    for p in pieces_by_z.get(base_key, []):
        supported.add(p)
        queue.append(p)
        
    while queue:
        curr = queue.pop(0)
        curr_cells = curr.cells_set
        
        next_z_key = round(curr.z + 9.6, 1)
        for p in pieces_by_z.get(next_z_key, []):
            if p not in supported:
                if curr_cells & p.cells_set:
                    supported.add(p)
                    queue.append(p)
        
        same_z_key = round(curr.z, 1)
        for p in pieces_by_z.get(same_z_key, []):
            if p not in supported:
                if curr_cells & p.cells_set:
                    supported.add(p)
                    queue.append(p)

        prev_z_key = round(curr.z - 9.6, 1)
        for p in pieces_by_z.get(prev_z_key, []):
            if p not in supported:
                if curr_cells & p.cells_set:
                    supported.add(p)
                    queue.append(p)
                    
    return len(supported) == len(piezas)

def podar_construccion(construccion) -> None:
    """Algoritmo de poda de piezas solapadas o sin soporte físico."""
    if not construccion.piezas:
        return

    non_overlapping_pieces = []
    for p in sorted(construccion.piezas, key=lambda x: (x.z, x.x, x.y)):
        overlap = False
        p_cells = p.cells_set
        for q in reversed(non_overlapping_pieces):
            if abs(p.z - q.z) < 1.0:
                if p_cells & q.cells_set:
                    overlap = True
                    break
        if not overlap:
            non_overlapping_pieces.append(p)
    construccion.piezas = non_overlapping_pieces

    if not construccion.piezas:
        return

    min_z = min(p.z for p in construccion.piezas)
    supported = set()
    queue = []

    for p in construccion.piezas:
        if abs(p.z - min_z) < 1.0 or p.z <= 0.1:
            supported.add(p)
            queue.append(p)

    while queue:
        curr = queue.pop(0)
        curr_cells = curr.cells_set

        for p in construccion.piezas:
            if p not in supported:
                dz = p.z - curr.z
                if (abs(dz) <= 12.0 or abs(p.z - (curr.z + curr.alto_mm)) < 1.0 or abs(curr.z - (p.z + p.alto_mm)) < 1.0):
                    if curr_cells & p.cells_set:
                        supported.add(p)
                        queue.append(p)

    if supported and len(supported) >= len(construccion.piezas) * 0.5:
        construccion.piezas = sorted([p for p in construccion.piezas if p in supported], key=lambda x: x.z)
