import asyncio
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from aplicacion.modelos.catalogo import CATALOG, MODELOS_OBJETIVO, PARAM_AG
from aplicacion.genetica.motor import ejecutar_ag
router = APIRouter()

class AGRunRequest(BaseModel):
    modelo_id: str = Field(default='OBJ_TORRE', description='ID del modelo objetivo')
    tamano_poblacion: Optional[int] = Field(default=None, ge=4, le=500)
    generaciones: Optional[int] = Field(default=None, ge=1, le=1000)
    tasa_cruce: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    tasa_mutacion: Optional[float] = Field(default=None, ge=0.0, le=1.0)

@router.get('/health', tags=['Diagnóstico'])
def health_check():
    return {'status': 'ok', 'proyecto': 'LEGO-GENOPT'}

@router.get('/catalog', tags=['Catálogo'])
def get_catalog():
    return list(CATALOG.values())

@router.get('/models', tags=['Catálogo'])
def get_models():
    return list(MODELOS_OBJETIVO.values())

@router.get('/params', tags=['Algoritmo Genético'])
def get_default_params():
    return PARAM_AG

@router.post('/run', tags=['Algoritmo Genético'])
async def run_genetic_algorithm(req: AGRunRequest):
    if req.modelo_id not in MODELOS_OBJETIVO:
        raise HTTPException(status_code=400, detail=f'Modelo {req.modelo_id} no válido.')
    try:
        resultado = await asyncio.to_thread(ejecutar_ag, modelo_id=req.modelo_id, tamano_poblacion=req.tamano_poblacion, generaciones=req.generaciones, tasa_cruce=req.tasa_cruce, tasa_mutacion=req.tasa_mutacion)
        return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Error en la ejecución del AG: {str(e)}')
