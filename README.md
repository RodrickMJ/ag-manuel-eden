# LEGO-GENOPT 🧱🤖

## 📌 ¿De qué trata el Algoritmo Genético (AG)?

LEGO-GENOPT es un sistema de **Algoritmo Genético (AG)** enfocado en la generación, simulación y optimización 3D de estructuras arquitectónicas y orgánicas con piezas LEGO.

El motor evolutivo optimiza construcciones mediante:
- **Población e Inicialización:** Generación paramétrica y procedimental de modelos (torre, puente, pirámide, coche, árbol, mecha, etc.).
- **Selección:** Selección por torneo ($k=3$).
- **Cruce (Crossover):** Intercambio de bloques por plano horizontal $Z$.
- **Mutación:** Mutaciones semánticas filtradas por paleta cromática.
- **Elitismo y Convergencia:** Preservación del mejor individuo por generación.
- **Evaluación Multiobjetivo (Fitness):**
  - Similitud de Forma ($S_{\text{voxel}}$ - IoU 3D).
  - Estabilidad Física ($R$ - Centro de Masa y soporte de studs).
  - Estética y Simetría ($E$ - Eje especular $X=15.0$ y compactación).
  - Costo y Consumo de Piezas ($C_{\text{norm}}$).
  - Poda BFS física para eliminar piezas flotantes sin soporte y colisiones.

---

## 🚀 Comandos para Ejecutar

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
