"""
===============================================================================
SERVIDOR PRINCIPAL Y ENTRADA DE LA APLICACIÓN - LEGO-GENOPT
===============================================================================
Ubicación: main.py
Responsabilidad: Instancia la aplicación FastAPI, configura CORS y monta las rutas.
===============================================================================
"""

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from aplicacion.api.rutas import router

app = FastAPI(
    title="LEGO-GENOPT API",
    description="Motor de Optimización Estructural 3D con Algoritmo Genético para Bloques LEGO",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
