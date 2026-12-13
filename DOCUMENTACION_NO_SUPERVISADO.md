# Documentación de Datos y Pruebas - Aprendizaje No Supervisado (Actividad 4)

## 1. Descripción de la Fuente de Datos
Para desarrollar el modelo no supervisado sobre el Sistema Inteligente de Rutas (TransMiCable Ciudad Bolívar – Troncal Caracas Sur), tomé como base el conjunto de datos **dataset_rutas_bogota.csv** (500 registros simulados a partir de los parámetros operativos reales de TransMilenio y Datos Abiertos Bogotá).

A diferencia de la actividad anterior con enfoque supervisado, en esta ocasión omití la variable objetivo (estrategia_recomendada) para que el modelo trabajara sin etiquetas previas, utilizando únicamente las 5 variables numéricas de entrada:

* **hora_viaje** (0 a 23): Hora de inicio del recorrido.
* **alerta_viento** (0 = No, 1 = Sí): Presencia de vientos fuertes en el cable aéreo.
* **min_tullave** (10 a 150): Minutos transcurridos desde la validación previa de la tarjeta TuLlave.
* **tiempo_total_min**: Duración total del recorrido en minutos.
* **costo_cop**: Costo total pagado en pesos colombianos ($3.500 o $7.000 COP).

Como resultado del agrupamiento se generó el archivo **dataset_clusters_bogota.csv**, que añade una columna final con el grupo asignado a cada viaje.

---

## 2. Metodología Aplicada (Agrupamiento K-Means)
Siguiendo el Capítulo 16 (Técnicas de agrupamiento) de Palma Méndez (2008), implementé en el archivo **modelo_no_supervisado.py** un modelo de particionamiento usando **K-Means** (con 3 clústeres) de la librería scikit-learn:

1. **Estandarización de datos (StandardScaler):** Escalé las 5 variables para evitar que la magnitud del costo en pesos (3.500 a 7.000) dominara el cálculo de distancias frente a variables pequeñas como la alerta de viento.
2. **Agrupamiento (K-Means):** Agrupé los 500 viajes en 3 perfiles buscando minimizar la distancia interna de cada grupo.
3. **Evaluación (Coeficiente de Silueta):** Medí qué tan bien definidos y separados quedaron los grupos resultantes.

---

## 3. Pruebas Realizadas y Análisis de Resultados
Al ejecutar el script en consola, el modelo obtuvo un **Coeficiente de Silueta de 0.4621**, lo que demuestra una separación clara y coherente entre los tres grupos formados:

| Clúster | Cantidad de Viajes | Hora Promedio | Alerta Viento | Min. TuLlave Promedio | Tiempo Total Promedio | Costo Promedio (COP) | Interpretación del Perfil Descubierto |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Clúster 0** | 184 | 10.86 | 1.00 (100%) | 56.20 min | 48.75 min | $3.500 | **Viajes con demora climática:** Aprovechan el transbordo gratuito TuLlave, pero presentan mayor tiempo de viaje por vientos fuertes en TransMiCable. |
| **Clúster 1** | 138 | 10.87 | 0.52 (52%) | 130.22 min | 43.17 min | $7.000 | **Viajes sin beneficio de transbordo:** Superan los 110 minutos de la ventana TuLlave y pagan doble pasaje. |
| **Clúster 2** | 178 | 11.61 | 0.00 (0%) | 58.72 min | 36.72 min | $3.500 | **Viajes óptimos y rápidos:** Condiciones climáticas favorables y transbordo gratuito aprovechado. |

**Conclusión de las pruebas:** Sin recibir reglas explícitas ni etiquetas previas, el algoritmo K-Means logró identificar por sí solo tres comportamientos reales de los usuarios del sistema: viajes óptimos, viajes demorados por el clima y viajes donde se pierde el subsidio de transbordo.
