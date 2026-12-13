# Documentación de Fuentes de Datos y Pruebas del Modelo Supervisado

## 1. Identificación y Descripción de las Fuentes de Datos
Para desarrollar el modelo de aprendizaje supervisado sobre el sistema de transporte masivo de Bogotá (**TransMiCable Ciudad Bolívar – Troncal Caracas Sur**), se tomó como referencia la información operativa pública de **TransMilenio / Datos Abiertos Bogotá** (horarios de servicios expresos H21/B21 y H75/B75 de 5:00 a 22:00, tiempos de recorrido por tramo, ventana de transbordo de 110 minutos de la tarjeta TuLlave y protocolos de reducción de velocidad por vientos en el cable aéreo).

A partir de estas condiciones reales, se desarrolló el script `generar_dataset.py` para construir el dataset sintético **`dataset_rutas_bogota.csv`** con **500 registros de viajes simulados**, estructurado con las siguientes variables:

* **`hora_viaje`** *(Numérica: 0 a 23)*: Hora del día en que el usuario inicia el recorrido.
* **`alerta_viento`** *(Binaria: 0 = No, 1 = Sí)*: Indica si hay alerta climática por vientos fuertes en Ciudad Bolívar.
* **`min_tullave`** *(Numérica: 10 a 150)*: Minutos transcurridos desde la última validación de la tarjeta TuLlave.
* **`tiempo_total_min`** *(Numérica)*: Duración total estimada del trayecto en minutos.
* **`costo_cop`** *(Numérica)*: Valor total del pasaje considerando el beneficio de transbordo.
* **`estrategia_recomendada`** *(Variable objetivo / Target)*: Clasifica la ruta óptima en tres categorías:
  1. `Expreso_Optimo`
  2. `Expreso_Con_Demora_Cable`
  3. `Ruta_Corriente_Nocturna`

---

## 2. Metodología del Modelo (Árbol de Decisión)
Siguiendo el **Capítulo 17 (Aprendizaje de árboles y reglas de decisión)** de *Palma Méndez (2008)*, se implementó en `modelo_supervisado.py` un clasificador **`DecisionTreeClassifier`** de `scikit-learn` utilizando el criterio de **entropía (`entropy`)** para medir la ganancia de información. El dataset se dividió en **80% entrenamiento** (400 registros) y **20% prueba** (100 registros).

---

## 3. Pruebas Realizadas y Resultados Obtenidos
Al ejecutar `python modelo_supervisado.py`, el modelo alcanzó una **exactitud (Accuracy) del 100%** sobre el conjunto de prueba, induciendo de forma automática las siguientes reglas de decisión sin que fueran programadas manualmente en el clasificador:

```text
|--- alerta_viento <= 0.50

|   |--- hora_viaje <= 4.50
|   |   |--- class: Ruta_Corriente_Nocturna
|   |--- hora_viaje >  4.50
|   |   |--- hora_viaje <= 22.50
|   |   |   |--- class: Expreso_Optimo
|   |   |--- hora_viaje >  22.50
|   |   |   |--- class: Ruta_Corriente_Nocturna
|--- alerta_viento >  0.50

|   |--- hora_viaje <= 4.50
|   |   |--- class: Ruta_Corriente_Nocturna
|   |--- hora_viaje >  4.50
|   |   |--- hora_viaje <= 22.50
|   |   |   |--- class: Expreso_Con_Demora_Cable
|   |   |--- hora_viaje >  22.50
|   |   |   |--- class: Ruta_Corriente_Nocturna
```

**Prueba de validación con un caso nuevo:**
* **Entrada:** `hora_viaje = 23`, `alerta_viento = 0`, `min_tullave = 45`
* **Predicción del modelo:** `Ruta_Corriente_Nocturna` (correcta, dado que los servicios expresos dejan de operar después de las 22:00).
