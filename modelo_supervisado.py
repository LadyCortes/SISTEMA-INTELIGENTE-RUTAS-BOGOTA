import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Cargar fuente de datos
df = pd.read_csv("dataset_rutas_bogota.csv")

# 2. Definir variables predictoras (X) y variable objetivo (y)
X = df[["hora_viaje", "alerta_viento", "min_tullave"]]
y = df["estrategia_recomendada"]

# 3. Dividir datos: 80% entrenamiento y 20% pruebas
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Crear y entrenar el modelo de Árbol de Decisión 
arbol = DecisionTreeClassifier(criterion="entropy", max_depth=4, random_state=42)
arbol.fit(X_train, y_train)

# 5. Evaluar el modelo con el conjunto de prueba
y_pred = arbol.predict(X_test)

print("=== RESULTADOS DEL MODELO SUPERVISADO ===")
print(f"Exactitud (Accuracy): {accuracy_score(y_test, y_pred) * 100:.2f}%\n")
print("Matriz de Confusión:\n", confusion_matrix(y_test, y_pred), "\n")
print("Reporte de Clasificación:\n", classification_report(y_test, y_pred))

# 6. Extraer reglas de decisión inducidas por el árbol
reglas_aprendidas = export_text(arbol, feature_names=["hora_viaje", "alerta_viento", "min_tullave"])
print("=== REGLAS DE DECISIÓN INDUCIDAS POR EL ÁRBOL ===")
print(reglas_aprendidas)

# 7. Prueba de predicción con un caso nuevo
nuevo_viaje = pd.DataFrame([[23, 0, 45]], columns=["hora_viaje", "alerta_viento", "min_tullave"])
prediccion = arbol.predict(nuevo_viaje)
print(f"Predicción para viaje a las 23:00 sin viento: {prediccion[0]}")
