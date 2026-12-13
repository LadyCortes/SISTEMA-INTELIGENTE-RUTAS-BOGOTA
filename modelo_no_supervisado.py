import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 1. Cargar el dataset (misma fuente de datos de transporte masivo)
df = pd.read_csv("dataset_rutas_bogota.csv")

# 2. Seleccionar SOLO variables numéricas SIN etiquetas (Aprendizaje No Supervisado)
columnas_cluster = ["hora_viaje", "alerta_viento", "min_tullave", "tiempo_total_min", "costo_cop"]
X = df[columnas_cluster]

# 3. Estandarizar variables (necesario en K-Means para que el costo en pesos no opaque la hora o el viento)
scaler = StandardScaler()
X_escalado = scaler.fit_transform(X)

# 4. Aplicar algoritmo de agrupamiento K-Means (Capítulo 16 - Palma Méndez)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster_asignado"] = kmeans.fit_predict(X_escalado)

# 5. Evaluar la calidad del agrupamiento (Coeficiente de Silueta: entre -1 y 1)
silueta = silhouette_score(X_escalado, df["cluster_asignado"])

print("=== RESULTADOS DEL MODELO NO SUPERVISADO (K-MEANS) ===")
print(f"Coeficiente de Silueta (Silhouette Score): {silueta:.4f}\n")

print("=== DISTRIBUCIÓN DE VIAJES POR CLÚSTER ===")
print(df["cluster_asignado"].value_counts(), "\n")

# 6. Analizar el perfil promedio (centroides) de cada grupo descubierto
print("=== PERFIL PROMEDIO DE CADA CLÚSTER DESCUBIERTO ===")
resumen_clusters = df.groupby("cluster_asignado")[columnas_cluster].mean().round(2)
print(resumen_clusters)

# 7. Guardar el dataset con los grupos descubiertos para documentación
df.to_csv("dataset_clusters_bogota.csv", index=False)
print("\nArchivo 'dataset_clusters_bogota.csv' generado con éxito.")

