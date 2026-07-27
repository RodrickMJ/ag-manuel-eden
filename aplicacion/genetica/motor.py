"""
===============================================================================
MOTOR DEL ALGORITMO GENÉTICO PRINCIPAL - LEGO-GENOPT
===============================================================================
Ubicación: aplicacion/genetica/motor.py
Responsabilidad:
  - Bucle evolutivo principal (generaciones).
  - Preservación de Elitismo.
  - Retorno de métricas e historial de convergencia del fitness.
===============================================================================
"""

import copy
from aplicacion.modelos.catalogo import PARAM_AG
from aplicacion.aptitud.evaluador import evaluar_fitness
from aplicacion.genetica.seleccion import seleccion_torneo
from aplicacion.genetica.cruce import cruce
from aplicacion.genetica.mutacion import mutar

def ejecutar_ag(modelo_id: str='OBJ_TORRE',
                tamano_poblacion: int=None,
                generaciones: int=None,
                tasa_cruce: float=None,
                tasa_mutacion: float=None,
                elitismo: float=None) -> dict:
    """Ejecuta el Algoritmo Genético y retorna el historial de convergencia y las mejores 3 soluciones."""
    from aplicacion.generadores.registro import generar_construccion_obj

    pop_size = tamano_poblacion or 20
    n_gen = generaciones or 15
    p_cruce = tasa_cruce if tasa_cruce is not None else PARAM_AG.get('tasa_cruce', 0.8)
    p_mutacion = tasa_mutacion if tasa_mutacion is not None else PARAM_AG.get('tasa_mutacion', 0.05)
    rate_elite = elitismo if elitismo is not None else PARAM_AG.get('elitismo', PARAM_AG.get('elitismo_porcentaje', 0.1))

    base = generar_construccion_obj(modelo_id)
    evaluar_fitness(base, modelo_id)

    poblacion = []
    poblacion.append(base.clone())
    while len(poblacion) < pop_size:
        var = base.clone()
        var = mutar(var, modelo_id, tasa=0.4)
        evaluar_fitness(var, modelo_id)
        poblacion.append(var)

    n_elite = max(1, int(pop_size * rate_elite))
    historial = []
    mejor_global = base.clone()
    evaluar_fitness(mejor_global, modelo_id)

    for gen in range(n_gen):
        for ind in poblacion:
            evaluar_fitness(ind, modelo_id)

        poblacion.sort(key=lambda c: c.fitness, reverse=True)

        if poblacion[0].fitness > mejor_global.fitness:
            mejor_global = poblacion[0].clone()

        f_best = round(poblacion[0].fitness, 4)
        f_avg = round(sum(c.fitness for c in poblacion) / len(poblacion), 4)
        f_worst = round(poblacion[-1].fitness, 4)

        historial.append({
            'generacion': gen + 1,
            'fitness_maximo': f_best,
            'fitness_promedio': f_avg,
            'fitness_minimo': f_worst,
            'mejor': f_best,
            'promedio': f_avg,
            'peor': f_worst,
            'piezas_mejor': len(poblacion[0].piezas)
        })

        nueva_poblacion = [c.clone() for c in poblacion[:n_elite]]

        while len(nueva_poblacion) < pop_size:
            padre1 = seleccion_torneo(poblacion, k=3)
            padre2 = seleccion_torneo(poblacion, k=3)

            if copy.copy(p_cruce) and (p_cruce >= 1.0 or copy.copy(p_cruce) > 0.0):
                hijo1, hijo2 = cruce(padre1, padre2, modelo_id)
            else:
                hijo1, hijo2 = padre1.clone(), padre2.clone()

            hijo1 = mutar(hijo1, modelo_id, tasa=p_mutacion)
            hijo2 = mutar(hijo2, modelo_id, tasa=p_mutacion)

            evaluar_fitness(hijo1, modelo_id)
            evaluar_fitness(hijo2, modelo_id)

            nueva_poblacion.append(hijo1)
            if len(nueva_poblacion) < pop_size:
                nueva_poblacion.append(hijo2)

        poblacion = nueva_poblacion

    poblacion.sort(key=lambda c: c.fitness, reverse=True)
    top3 = [c.to_dict() for c in poblacion[:3]]

    return {
        'modelo_id': modelo_id,
        'generaciones': n_gen,
        'generaciones_ejecutadas': n_gen,
        'tamano_poblacion': pop_size,
        'historial_fitness': historial,
        'mejor_fitness': top3[0]['fitness'],
        'mejor_resultado': top3[0],
        'top3': top3,
        'top_3': top3,
        'ldraw_mejor': mejor_global.to_ldraw()
    }
