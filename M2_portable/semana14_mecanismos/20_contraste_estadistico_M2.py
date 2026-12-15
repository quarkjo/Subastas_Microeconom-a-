
import pandas as pd
import numpy as np
from pathlib import Path

# 1. Cargar la base de análisis

ruta_datos = Path("datos")

base = pd.read_csv(
    ruta_datos / "M2_base_analisis_v12.csv"
)

# 2. Separar las observaciones por modalidad

sobre = base.loc[
    base["modalidad_de_contratacion"] ==
    "Enajenación de bienes con sobre cerrado",
    "vra_analisis_pct"
].to_numpy()

subasta = base.loc[
    base["modalidad_de_contratacion"] ==
    "Enajenación de bienes con subasta",
    "vra_analisis_pct"
].to_numpy()

# 3. Calcular la diferencia observada

diferencia_observada = (
    np.median(sobre) - np.median(subasta)
)

print("Observaciones sobre cerrado:", len(sobre))

print("Observaciones subasta:", len(subasta))

print("Diferencia observada:", round(diferencia_observada, 4))

# 4. Unir las observaciones

datos_combinados = np.concatenate([sobre, subasta])

# 5. Configurar la prueba de permutacion

n_permutaciones = 10000

rng = np.random.default_rng(42)

diferencias_simuladas = np.zeros(n_permutaciones)

# 6. Realizar las permutaciones

for i in range(n_permutaciones):

    datos_mezclados = rng.permutation(datos_combinados)

    sobre_simulado = datos_mezclados[:len(sobre)]

    subasta_simulada = datos_mezclados[len(sobre):]

    diferencias_simuladas[i] = (
        np.median(sobre_simulado)
        - np.median(subasta_simulada)
    )

print("\nPRUEBA DE PERMUTACION")

print("Permutaciones realizadas:", len(diferencias_simuladas))

print("Primeras 10 diferencias:")

print(diferencias_simuladas[:10])


# 7. Calcular el valor p bilateral

casos_extremos = np.sum(
    np.abs(diferencias_simuladas)
    >= np.abs(diferencia_observada)
)

valor_p = (
    (casos_extremos + 1)
    / (n_permutaciones + 1)
)

print("\nRESULTADOS DEL CONTRASTE")

print("Diferencia observada:", round(diferencia_observada, 4))

print("Permutaciones extremas:", casos_extremos)

print("Valor p:", round(valor_p, 4))

# 8. Decision estadistica

alpha = 0.05

if valor_p < alpha:
    print("Se rechaza la hipotesis nula")
else:
    print("No se rechaza la hipotesis nula")



# 9. Contraste por tipo de bien

resultados_grupos = []

for grupo, datos_grupo in base.groupby("grupo_economico"):

    sobre_grupo = datos_grupo.loc[
        datos_grupo["modalidad_de_contratacion"] ==
        "Enajenación de bienes con sobre cerrado",
        "vra_analisis_pct"
    ].to_numpy()

    subasta_grupo = datos_grupo.loc[
        datos_grupo["modalidad_de_contratacion"] ==
        "Enajenación de bienes con subasta",
        "vra_analisis_pct"
    ].to_numpy()

    # Diferencia observada

    diferencia_grupo = (
        np.median(sobre_grupo)
        - np.median(subasta_grupo)
    )

    # Combinar las observaciones

    combinados_grupo = np.concatenate(
        [sobre_grupo, subasta_grupo]
    )

    rng = np.random.default_rng(42)

    permutaciones_grupo = np.zeros(n_permutaciones)

    # Realizar las permutaciones

    for i in range(n_permutaciones):

        mezclados = rng.permutation(combinados_grupo)

        sobre_sim = mezclados[:len(sobre_grupo)]

        subasta_sim = mezclados[len(sobre_grupo):]

        permutaciones_grupo[i] = (
            np.median(sobre_sim)
            - np.median(subasta_sim)
        )

    # Calcular el valor p

    extremos = np.sum(
        np.abs(permutaciones_grupo)
        >= np.abs(diferencia_grupo)
    )

    p_grupo = (
        (extremos + 1)
        / (n_permutaciones + 1)
    )

    # Guardar los resultados

    resultados_grupos.append({
        "grupo": grupo,
        "n_sobre": len(sobre_grupo),
        "n_subasta": len(subasta_grupo),
        "diferencia_mediana": diferencia_grupo,
        "valor_p": p_grupo
    })

# Convertir los resultados en una tabla

tabla_contrastes = pd.DataFrame(resultados_grupos)

print("\nCONTRASTES POR TIPO DE BIEN")

print(tabla_contrastes.round(4).to_string(index=False))


