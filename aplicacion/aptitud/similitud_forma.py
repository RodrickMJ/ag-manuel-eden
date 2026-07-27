"""
===============================================================================
CÁLCULO DE SIMILITUD DE FORMA 3D (VOXEL IOU) - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/aptitud/similitud_forma.py
Responsabilidad:
  - Discretización de piezas en vóxeles unitarios (x, y, z).
  - Cálculo de la Intersección sobre Unión (IoU): S = |V_ind INTERSECCIÓN V_target| / |V_ind UNIÓN V_target|.
===============================================================================
"""

TARGET_VOXELS_CACHE = {}

def obtener_voxels(c) -> set:
    """Discretiza la construcción en vóxeles 3D unitarios (stud x stud x nivel)."""
    if hasattr(c, '_voxels_cache') and c._voxels_cache is not None:
        return c._voxels_cache
    voxels = set()
    for p in c.piezas:
        w_studs = p.ancho_studs
        l_studs = p.largo_studs
        h_levels = max(1, int(round(p.alto_mm / 9.6)))
        z_level = int(round(p.z / 9.6))
        for x in range(p.x, p.x + w_studs):
            for y in range(p.y, p.y + l_studs):
                for z in range(z_level, z_level + h_levels):
                    voxels.add((x, y, z))
    c._voxels_cache = voxels
    return voxels

def obtener_target_voxels(modelo_id: str) -> set:
    """Obtiene y almacena en caché el conjunto de vóxeles objetivo del modelo de referencia."""
    if modelo_id not in TARGET_VOXELS_CACHE:
        from aplicacion.generadores.registro import generar_construccion_obj
        target_const = generar_construccion_obj(modelo_id)
        TARGET_VOXELS_CACHE[modelo_id] = obtener_voxels(target_const)
    return TARGET_VOXELS_CACHE[modelo_id]

def calcular_similitud_forma(c, target_voxels: set) -> float:
    """Calcula la puntuación de similitud de forma S_voxel IoU [0.0, 1.0]."""
    if not c.piezas or not target_voxels:
        return 0.0
    c_voxels = obtener_voxels(c)
    if not c_voxels:
        return 0.0
    interseccion = len(c_voxels & target_voxels)
    union = len(c_voxels | target_voxels)
    return round(interseccion / union if union > 0 else 0.0, 4)
