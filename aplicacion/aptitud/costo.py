from aplicacion.modelos.catalogo import CATALOG, MODELOS_OBJETIVO

def calcular_costo(c, modelo_id: str) -> float:
    if not c.piezas:
        return 0.0
    modelo = MODELOS_OBJETIVO[modelo_id]
    pmax = modelo.get('piezas_max_permitidas', 200)
    total_cost = 0.0
    for p in c.piezas:
        info = CATALOG[p.pieza_id]
        costo_tipo = info['ancho_studs'] * info['largo_studs']
        total_cost += costo_tipo
    max_cost = pmax * 12.0
    c_norm = total_cost / max_cost
    return round(min(1.0, max(0.0, c_norm)), 4)
