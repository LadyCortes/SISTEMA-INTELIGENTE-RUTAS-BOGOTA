import random
import pandas as pd
from buscador import encontrar_ruta_optima

def generar_datos_historicos(n_muestras=500):
    registros = []
    origen = "Mirador del Paraiso"
    destino = "Restrepo"

    for _ in range(n_muestras):
        hora = random.randint(0, 23)
        alerta_viento = random.choice([True, False])
        min_tullave = random.randint(10, 150)

        ruta, tiempo_total, costo_total = encontrar_ruta_optima(
            origen, destino, hora_viaje=hora, alerta_viento=alerta_viento, min_tullave=min_tullave
        )

        servicios_usados = [paso["servicio"] for paso in ruta]
        usa_expreso = any("H21" in s or "H75" in s for s in servicios_usados)

        if alerta_viento and usa_expreso:
            clase_ruta = "Expreso_Con_Demora_Cable"
        elif usa_expreso:
            clase_ruta = "Expreso_Optimo"
        else:
            clase_ruta = "Ruta_Corriente_Nocturna"

        registros.append({
            "hora_viaje": hora,
            "alerta_viento": int(alerta_viento),
            "min_tullave": min_tullave,
            "tiempo_total_min": tiempo_total,
            "costo_cop": costo_total,
            "estrategia_recomendada": clase_ruta
        })

    df = pd.DataFrame(registros)
    df.to_csv("dataset_rutas_bogota.csv", index=False)
    print(f"Dataset generado con exito: {len(df)} registros guardados.")

if __name__ == "__main__":
    generar_datos_historicos()