"""
===============================================================================
MÓDULO DE GENOTIPO DE PIEZA - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/modelos/pieza.py
Responsabilidad: Representación del Genotipo (bloque individual colocado).
===============================================================================
"""

from aplicacion.modelos.catalogo import CATALOG

class PiezaColocada:
    """GENOTIPO: Representa un gen individual (bloque colocado en el espacio 3D)."""
    def __init__(self, pieza_id: str, x: int, y: int, z: float, orientacion: int):
        self._pieza_id = pieza_id
        self._x = x
        self._y = y
        self.z = z
        self._orientacion = orientacion
        self.recalcular_geometria()

    def recalcular_geometria(self):
        self.info = CATALOG.get(self._pieza_id, {})
        self.alto_mm = self.info.get('alto_mm', 9.6)
        self.ancho_studs = self.info.get('ancho_studs', 2) if self._orientacion in (0, 180) else self.info.get('largo_studs', 2)
        self.largo_studs = self.info.get('largo_studs', 2) if self._orientacion in (0, 180) else self.info.get('ancho_studs', 2)
        self.ancho = self.ancho_studs
        self.largo = self.largo_studs
        self._cells = [(self._x + i, self._y + j) for i in range(self.ancho) for j in range(self.largo)]
        self.cells_set = set(self._cells)

    @property
    def pieza_id(self): return self._pieza_id
    @pieza_id.setter
    def pieza_id(self, new_id): self._pieza_id = new_id; self.recalcular_geometria()
    @property
    def x(self): return self._x
    @x.setter
    def x(self, val): self._x = val; self.recalcular_geometria()
    @property
    def y(self): return self._y
    @y.setter
    def y(self, val): self._y = val; self.recalcular_geometria()
    @property
    def orientacion(self): return self._orientacion
    @orientacion.setter
    def orientacion(self, val): self._orientacion = val; self.recalcular_geometria()
    @property
    def cells(self): return self._cells

    def to_dict(self):
        color = self.info.get('color', '#ff0000')
        return {
            'pieza_id': self.pieza_id, 'x': self.x, 'y': self.y, 'z': self.z,
            'orientacion': self.orientacion, 'ancho_studs': self.ancho_studs,
            'largo_studs': self.largo_studs, 'alto_mm': self.alto_mm, 'color': color
        }
