# LEGO-GENOPT 🧱🤖

> 📝 **¿Tienes que exponer este proyecto?** Hemos creado una guía detallada organizada por temas para la presentación. Consulta la [Guía de Exposición](file:///c:/Users/herma/Desktop/ag/GUIA_EXPOSICION.md) para saber exactamente qué archivos y funciones mostrar para cada concepto de algoritmo genético y desarrollo web.

LEGO-GENOPT es un sistema de generación matemática, simulación y optimización de estructuras arquitectónicas y orgánicas generadas por bloques **LEGO**. El proyecto interconecta un **algoritmo genético** con un motor geométrico 3D y un backend impulsado por **FastAPI**, generando piezas interconectadas de manera paramétrica y estéticamente agradables.

---

## 🏗️ Arquitectura del Proyecto

El corazón y la estructura del proyecto se dividen en los siguientes módulos fundamentales:

### 1. Backend API (`main.py`)
Servidor asíncrono construido en **FastAPI**. Controla la canalización de peticiones desde el Frontend web interactivo.
- **`GET /catalog`**: Recupera el catálogo completo de piezas (Geometría, Peso y Colores Mapeados).
- **`GET /models`**: Lista los modelos objetivo a construir.
- **`POST /run`**: Inicia la optimización algorítmica para el modelo objetivo solicitado (Thread Asíncrono). El payload permite ajustar el elitismo, tasa de cruce, mutación, tamaño de población y generaciones.

### 2. Motor de Modelos y Generadores (`lego_model.py`)
El motor de generación procedimental. Reemplaza el diseño manual al codificar mediante algoritmos funcionales las iteraciones necesarias para armar cada modelo utilizando piezas LEGO estándar (`1x2`, `1x4`, `2x2`, `2x4`, `2x6` en orientaciones ortogonales `0°` y `90°`). 
Incluye generadores pre-programados como:
- **Arquitectónicos:** `OBJ_TORRE` (25 niveles, cambio cromático), `OBJ_PUENTE` (6 pilares colgantes), `OBJ_CASTILLO`, `OBJ_PIRAMIDE` (Cuerpo macizo paramétrico).
- **Transporte:** `OBJ_COCHE` (F1 con alerones), `OBJ_AVION`, `OBJ_BARCO` (Esquelo de galeón cerrado con velas).
- **Orgánicos y Ficción:** `OBJ_PERRO` (Mecánico con ojos biónicos), `OBJ_ARBOL`, `OBJ_MECHA` (Basado en estética EVA-01 con gran volumetría de hombreras y cuello eyectado).

### 3. Asignación Cromática Semántica (`_cb()`)
En vez de utilizar colores planos o aleatoriedad abstracta ("ruido visual"), el motor filtra el Catálogo LEGO (`data/catalog.json`) al inyectar bloques para otorgarles una estética temática:
- El tronco del árbol es rígidamente **Marrón**, mientras la copa es **Verde Oscuro**.
- La nave/Mecha prioriza tonos dominantes **Púrpura y Verde Neón** coherentes a su diseño.
- Esto elimina las texturas caóticas, seleccionando dinámicamente el `Pieza ID` exacto acorde al Hexadecimal Semántico requerido sin frenar el flujo del generador.

### 4. Algoritmo Genético y Optimización (`ag.py` y `fitness.py`)
Se encarga de evaluar, evolucionar y mutar construcciones. Inicialmente los parámetros de entrada se cruzan para mejorar sus funciones heurísticas:
- **Función Fitness (`fitness.py`):** Evalúa heurísticas fundamentales como:
  1. **Ajuste Espacial de Bounding Box**: Penaliza bloques fuera de matriz.
  2. **Intersecciones Físicas (Choques)**: Rastreo 3D para evitar que dos piezas coexistan en el mismo volumen.
  3. **Conectividad Mínima (Física Estática)**: Descalifica estructuras que generen nubes de bloques "flotantes" que colapsarían por gravedad.
  4. **Distribución del Centro de Masa (Simetría)**.
- **Algoritmo Base (`ag.py`):** Utiliza Selección por Torneo, Crossover por cortes de genotipo (arreglos de piezas), y Mutaciones puntuales que desplazan ligeramente los bloques u orientaciones.

---

## 🚀 Despliegue Local

### Opción A: Usando Docker (Recomendado 🐳)
Si tienes Docker y Docker Compose instalados, puedes compilar y levantar ambos servicios (API Backend y UI Frontend) con los siguientes comandos:
```bash
# 1. Compilar las imágenes de forma limpia
docker compose build --no-cache

# 2. Levantar los servicios en segundo plano (modo detached)
docker compose up -d
```
* **Frontend Web (Interfaz)**: Disponible en `http://localhost:8080`
* **API Backend (FastAPI)**: Disponible en `http://localhost:8000`
* **Documentación Interactiva (Swagger)**: Disponible en `http://localhost:8000/docs`

#### Monitorear Logs de los Contenedores
Para inspeccionar la salida en consola y depurar:
* **Ver logs de ambos servicios y seguirlos en tiempo real:**
  ```bash
  docker compose logs -f
  ```
* **Ver logs únicamente del Backend (API FastAPI):**
  ```bash
  docker compose logs -f backend
  ```
* **Ver logs únicamente del Frontend (Servidor Nginx):**
  ```bash
  docker compose logs -f frontend
  ```

### Opción B: Ejecución Manual Local

#### Requisitos
- **Python 3.10+** instalado en el sistema.
- Dependencias básicas:
  ```bash
  pip install fastapi uvicorn pydantic
  ```

#### Arrancar la API
Despliega el servidor en el entorno de desarrollo:
```bash
python main.py
```
La aplicación inicia en `http://localhost:8000`.

#### Cliente Frontend (UI Web)
Puedes abrir el archivo `index.html` directamente en tu navegador (ej. haciendo doble clic o usando la extensión Live Server de VS Code). Este se comunicará con el backend en `http://localhost:8000`.

---

## 📌 Recomendaciones de Mantenimiento y Configuración
1. **Actualización de Catálogo (`update_catalog.py`)**: Si deseas agregar un bloque nuevo (Ej. un engranaje LEGO Technic) o ampliar paleta de colores, ejecuta este script. Actualizará y normalizará dinámicamente la base de datos `catalog.json`.
2. **Generadores (`lego_model.py`)**: Cada que se programa un modelo adicional, su topología debe adherirse estrictamente al grid virtual `z = nivel * 9.6` y matriz de coordenadas `X`, `Y` enteras, alineándose así con el motor de validación de gravedad universal de la API.
