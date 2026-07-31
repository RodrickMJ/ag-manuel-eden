import random

def seleccion_torneo(poblacion: list, k: int=3):
    candidatos = random.sample(poblacion, min(k, len(poblacion)))
    return max(candidatos, key=lambda c: c.fitness)
