# 🗺️ Guía de Exposición y Acordeón Backend: LEGO-GENOPT (100% Español) 🧱🤖

---

## 📂 1. Árbol de Directorios del Backend (`aplicacion/`)

```text
c:\Users\herma\Desktop\ag\
├── main.py                                  # Entrada principal que arranca FastAPI
├── aplicacion/                              # PAQUETE PRINCIPAL TOTALMENTE EN ESPAÑOL
│   ├── api/
│   │   └── rutas.py                         # Endpoints REST (/health, /catalog, /models, /params, /run)
│   ├── fisica/
│   │   └── poda.py                          # Algoritmo de Poda BFS, Gravedad y Detección de Colisiones
│   ├── aptitud/
│   │   ├── estabilidad.py                   # Estabilidad Física, Centro de Masa (CM) y Resistencia
│   │   ├── estetica.py                      # Simetría Especular (X=15.0) y Compactación Espacial
│   │   ├── costo.py                         # Costo y Consumo Normalizado de Piezas (C_norm)
│   │   ├── similitud_forma.py               # Similitud Voxel IoU 3D (S_voxel)
│   │   └── evaluador.py                     # Evaluador Multiobjetivo Total F(C)
│   ├── genetica/
│   │   ├── seleccion.py                     # Selección por Torneo k=3
│   │   ├── cruce.py                         # Cruce Horizontal por Corte Z (< 290 mm)
│   │   ├── mutacion.py                      # Mutaciones Semánticas (Filtrado por Color)
│   │   └── motor.py                         # Motor Evolutivo Principal con Elitismo
│   ├── generadores/
│   │   ├── generador_torre.py               # Generador Burj Khalifa Sólido (100% Gapless)
│   │   ├── generador_puente.py              # Generador Puente de Suspensión
│   │   ├── generadores_base.py              # Generadores de Coche, Árbol, Pirámide, etc.
│   │   └── registro.py                      # Fábrica y Registro de Generadores Procedimentales
│   └── modelos/
│       ├── catalogo.py                      # Carga del Catálogo JSON y Constantes
│       ├── pieza.py                         # Genotipo (Clase PiezaColocada)
│       └── construccion.py                  # Fenotipo (Clase Construccion)
└── GUIA_EXPOSICION.md                       # Guía de Exposición y Acordeón Técnico
```

---

## 📍 2. Mapa Directo "Pregunta del Profe ➔ Archivo Exacto a Abrir"

| Pregunta del Profesor / Evaluador | Carpeta y Archivo a Abrir | Función Exacta | Explicación Técnica para Decir en Voz Alta |
| :--- | :--- | :--- | :--- |
| **"¿Dónde calculan la poda y gravedad?"** | **[`aplicacion/fisica/poda.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/fisica/poda.py)** | `podar_construccion()` y `verificar_flotantes_bfs()` | *"Aplica una Búsqueda en Anchura (BFS) desde el suelo $z=0$ para eliminar piezas flotantes sin soporte y remover colisiones."* |
| **"¿Dónde está la estabilidad y Centro de Masa?"** | **[`aplicacion/aptitud/estabilidad.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/aptitud/estabilidad.py)** | `calcular_estabilidad()` | *"Calcula los contactos entre studs ($\sum c_i r_i$) y la desviación del Centro de Masa ($CM$) respecto al centroide de la base ($B$)."* |
| **"¿Dónde calculan la simetría y estética?"** | **[`aplicacion/aptitud/estetica.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/aptitud/estetica.py)** | `calcular_estetica()` | *"Calcula la distancia especular respecto al eje $X=15.0$ studs y la compactación del volumen de piezas contra la caja $V_{\text{piezas}}/V_{\text{caja}}$."* |
| **"¿Dónde calculan la similitud de forma (IoU 3D)?"** | **[`aplicacion/aptitud/similitud_forma.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/aptitud/similitud_forma.py)** | `calcular_similitud_forma()` | *"Discretiza la figura en vóxeles 3D unitarios y calcula el solapamiento $S_{\text{voxel}} = \frac{\|V_{\text{ind}} \cap V_{\text{target}}\|}{\|V_{\text{ind}} \cup V_{\text{target}}\|}$."* |
| **"¿Dónde combinan todas las métricas de fitness?"** | **[`aplicacion/aptitud/evaluador.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/aptitud/evaluador.py)** | `evaluar_fitness()` | *"Evalúa la función multiobjetivo $F(C) = 0.50 \cdot S_{\text{voxel}} + 0.25 \cdot R - 0.05 \cdot C_{\text{norm}} + 0.20 \cdot E$."* |
| **"¿Dónde están las mutaciones del Algoritmo Genético?"** | **[`aplicacion/genetica/mutacion.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/genetica/mutacion.py)** | `mutar()` | *"Realiza cambios aleatorios (mover, reemplazar, agregar, eliminar) respetando la paleta de colores oficial del modelo."* |
| **"¿Dónde hacen el cruce (crossover) entre padres?"** | **[`aplicacion/genetica/cruce.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/genetica/cruce.py)** | `cruce()` | *"Elige un plano horizontal Z en la figura (< 290 mm) e intercambia los bloques superiores e inferiores entre los dos padres."* |
| **"¿Dónde ejecutan el ciclo evolutivo completo?"** | **[`aplicacion/genetica/motor.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/genetica/motor.py)** | `ejecutar_ag()` | *"Mantiene la población, aplica elitismo para preservar la mejor solución y registra la curva de convergencia por generación."* |
| **"¿Dónde está la torre Burj Khalifa sólida?"** | **[`aplicacion/generadores/generador_torre.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/generadores/generador_torre.py)** | `generar_torre()` | *"Construye la arquitectura por niveles (144 studs base, 64 studs nivel medio, 16 studs nivel alto, 4 cilindros y aguja)."* |
| **"¿Dónde están las rutas/endpoints de la API?"** | **[`aplicacion/api/rutas.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/api/rutas.py)** | `run_genetic_algorithm()` | *"Expone los endpoints REST y ejecuta el AG en un hilo asíncrono con `asyncio.to_thread` para no congelar el servidor."* |
| **"¿Dónde está la clase de cada bloque/gen?"** | **[`aplicacion/modelos/pieza.py`](file:///c:/Users/herma/Desktop/ag/aplicacion/modelos/pieza.py)** | Clase `PiezaColocada` | *"Guarda la posición 3D $(x,y,z)$, orientación, tipo de bloque y calcula sus celdas ocupadas."* |

---

## 🧮 3. Fórmulas Matemáticas del Sistema

1. **Fitness Total Multiobjetivo**:
   $$F(C) = 0.50 \cdot S_{\text{voxel}} + 0.25 \cdot R - 0.05 \cdot C_{\text{norm}} + 0.20 \cdot E$$
2. **Estabilidad Física ($R$)**:
   $$R = 0.5 \cdot \left( \frac{1}{N} \sum_{i=1}^{N} c_i r_i \right) + 0.5 \cdot \max\left(0, 1 - \frac{d_{\text{CM}}}{d_{\text{max}}}\right)$$
3. **Similitud Voxel IoU ($S_{\text{voxel}}$)**:
   $$S_{\text{voxel}} = \frac{|V_{\text{solución}} \cap V_{\text{objetivo}}|}{|V_{\text{solución}} \cup V_{\text{objetivo}}|}$$
4. **Estética y Simetría ($E$)**:
   $$E = 0.5 \cdot \left(1 - \frac{\sum d_{\text{min\_ref}}}{D_{\text{max}}}\right) + 0.5 \cdot \left(\frac{V_{\text{piezas}}}{V_{\text{caja}}}\right)$$

---

## 🚀 4. Comandos para Ejecutar

en la terminal antes abrir la aplicacion de docker desktop despues poner los siguientes comandos en visual no en la app de docker

en visual escribi . 
# docker-compose build --no-cache
y luego 
# docker-compose up -d
despues para ver si funciona el servidor en la terminal poner 
# docker-compose logs -f
si vez que no salio ningun detalle significa que el servidor esta corriendo y no hay errores
despues para ver el frontend entra en el navegador a:
# http://localhost:8080/


```bash
# Iniciar servidor Uvicorn FastAPI
python main.py
```
* **Documentación Interactiva (Swagger UI)**: `http://127.0.0.1:8000/docs`
