
# %% 1. Importar Pandas

import pandas as pd

# %% 2. Cargar la muestra competitiva

df = pd.read_csv("datos/M2_muestra_competitiva.csv")

# %% 3. Diagnóstico estadístico del VRA

print(df["recaudo_relativo"].describe(
    percentiles=[0.01, 0.05, 0.25, 0.50,
                 0.75, 0.95, 0.99]
).round(2))

# %% 5. Identificar observaciones sospechosas

limite_inferior = 20
limite_superior = 500

valores_bajos = df[
    df["recaudo_relativo"] < limite_inferior
].copy()

valores_altos = df[
    df["recaudo_relativo"] > limite_superior
].copy()

intervalo = df[
    df["recaudo_relativo"].between(
        limite_inferior, limite_superior
    )
].copy()

print("VRA inferior al 20%:", len(valores_bajos))
print("VRA superior al 500%:", len(valores_altos))
print("VRA entre 20% y 500%:", len(intervalo))
print("Total:", len(df))
