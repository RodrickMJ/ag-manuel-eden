"""
===============================================================================
CRUCE HORIZONTAL (CROSSOVER POR PLANO Z) - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/genetica/cruce.py
Responsabilidad:
  - Selecciona un plano de corte horizontal Z aleatorio (< 290.0 mm).
  - Hijo 1 = Inferior Padre 1 + Superior Padre 2.
  - Hijo 2 = Inferior Padre 2 + Superior Padre 1.
===============================================================================
"""

import random, copy
from typing import Tuple
from aplicacion.modelos.construccion import Construccion

def cruce(padre1: Construccion, padre2: Construccion, modelo_id: str) -> Tuple[Construccion, Construccion]:
    """Operador de Cruce (Crossover)."""
    p1 = padre1.piezas
    p2 = padre2.piezas
    if len(p1) < 2 or len(p2) < 2:
        return (padre1.clone(), padre2.clone())

    z_vals = sorted(list(set([p.z for p in p1 if 0 < p.z < 290.0])))
    if not z_vals:
        return (padre1.clone(), padre2.clone())
        
    corte_z = random.choice(z_vals)
    h1_p = [copy.deepcopy(p) for p in p1 if p.z < corte_z] + [copy.deepcopy(p) for p in p2 if p.z >= corte_z]
    h2_p = [copy.deepcopy(p) for p in p2 if p.z < corte_z] + [copy.deepcopy(p) for p in p1 if p.z >= corte_z]
    h1 = Construccion(piezas=h1_p)
    h2 = Construccion(piezas=h2_p)
    return (h1, h2)
