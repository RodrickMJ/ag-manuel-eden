"""
===============================================================================
MÓDULO DE FENOTIPO DE CONSTRUCCIÓN - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/modelos/construccion.py
Responsabilidad: Representación del Fenotipo (estructura completa ensamblada).
===============================================================================
"""

import copy
from aplicacion.modelos.pieza import PiezaColocada

class Construccion:
    """FENOTIPO: Representa la estructura completa expresada por el conjunto de genes."""
    def __init__(self, piezas=None):
        self.piezas = piezas if piezas is not None else []
        self.fitness = 0.0
        self.fitness_detalle = {}

    @property
    def altura_total_mm(self):
        return max([0.0] + [p.z + p.alto_mm for p in self.piezas])

    def es_valida(self) -> bool:
        """Delega la validación física al módulo aplicacion/fisica/poda.py."""
        from aplicacion.fisica.poda import verificar_colisiones, verificar_flotantes_bfs
        return verificar_colisiones(self.piezas) and verificar_flotantes_bfs(self.piezas)

    def podar(self) -> None:
        """Delega el algoritmo de poda al módulo aplicacion/fisica/poda.py."""
        from aplicacion.fisica.poda import podar_construccion
        podar_construccion(self)
        self._voxels_cache = None

    def clone(self):
        c = Construccion()
        for p in self.piezas:
            c.piezas.append(PiezaColocada(p.pieza_id, p.x, p.y, p.z, p.orientacion))
        c.fitness = self.fitness
        c.fitness_detalle = copy.deepcopy(getattr(self, 'fitness_detalle', {}))
        c._voxels_cache = getattr(self, '_voxels_cache', None)
        return c

    def to_ldraw(self) -> str:
        ldraw_lines = ["0 LEGO-GENOPT Modelo Optimizado", "0 Nombre: modelo.ldr", "0 Autor: Antigravity AI"]
        ldraw_colors = {"rojo": 4, "azul": 1, "blanco": 15, "amarillo": 14, "naranja": 25, "gris": 7, "gris oscuro": 8, "verde": 2, "violeta": 10, "magenta": 29, "rosa": 13, "lima": 27, "cian": 1, "negro": 0, "transparente": 36}
        ldraw_parts = {"BLK_1x2": "3004.dat", "BLK_1x4": "3010.dat", "BLK_2x2": "3003.dat", "BLK_2x4": "3001.dat", "BLK_2x6": "2456.dat", "CON_1x1": "4589.dat", "ESP_1x2": "32000.dat", "ESP_2x2": "3003.dat", "HEX_2x2": "2357.dat", "RND_2x2": "30068.dat", "ROM_2x2": "2357.dat", "SLP_2x1": "3040.dat", "WHL_2x2": "6014.dat", "GLS_2x4": "3001.dat", "GLS_2x2": "3003.dat", "GLS_1x2": "3004.dat"}
        for p in self.piezas:
            color_name = p.info.get("color_nombre", "rojo").lower()
            color_code = ldraw_colors.get(color_name, 4)
            part_prefix = p.pieza_id[:7]
            part_file = ldraw_parts.get(part_prefix, "3001.dat")
            x_ldraw = (p.x + p.ancho_studs / 2.0) * 20.0 - 240.0
            y_ldraw = -p.z * 2.5
            z_ldraw = (p.y + p.largo_studs / 2.0) * 20.0 - 240.0
            if p.orientacion in (90, 270):
                r_mat = "0 0 1 0 1 0 -1 0 0"
            else:
                r_mat = "1 0 0 0 1 0 0 0 1"
            ldraw_lines.append(f"1 {color_code} {x_ldraw:.1f} {y_ldraw:.1f} {z_ldraw:.1f} {r_mat} {part_file}")
        return "\n".join(ldraw_lines)

    def to_dict(self):
        return {
            'piezas': [p.to_dict() for p in self.piezas],
            'altura_total_mm': self.altura_total_mm,
            'fitness': round(self.fitness, 4),
            'fitness_detalle': getattr(self, 'fitness_detalle', {}),
            'total_piezas': len(self.piezas),
            'num_piezas': len(self.piezas)
        }
