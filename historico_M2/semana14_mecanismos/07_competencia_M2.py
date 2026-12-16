
# %% 1. Importar Pandas
import pandas as pd

# %% 2. Cargar nuestra base de datos
df = pd.read_csv("datos/M2_secop_limpio.csv")

# %% 3. Seleccionar el periodo de estudio
df["fecha_de_publicacion_del"] = pd.to_datetime(
    df["fecha_de_publicacion_del"], errors="coerce"
)

df = df[
    df["fecha_de_publicacion_del"].dt.year.between(2020, 2026)
].copy()

# %% 4. Contar los proveedores registrados
print(df["proveedores_unicos_con"].value_counts().sort_index())

# %% 5. Clasificar los procedimientos según competencia

sin_proveedores = df[df["proveedores_unicos_con"] == 0].copy()

un_proveedor = df[df["proveedores_unicos_con"] == 1].copy()

competencia = df[df["proveedores_unicos_con"] >= 2].copy()

print("Cero proveedores:", len(sin_proveedores))
print("Un proveedor:", len(un_proveedor))
print("Dos o más proveedores:", len(competencia))


# %% 6. Comparar las medianas del VRA

print("MEDIANAS DEL VALOR RELATIVO DE ADJUDICACIÓN")

print("Cero proveedores:",
      sin_proveedores["recaudo_relativo"].median())

print("Un proveedor:",
      un_proveedor["recaudo_relativo"].median())

print("Dos o más proveedores:",
      competencia["recaudo_relativo"].median())


# %% 7. Competencia según modalidad

df["grupo_competencia"] = df["proveedores_unicos_con"].apply(
    lambda n: "0 proveedores" if n == 0
    else "1 proveedor" if n == 1
    else "2 o más proveedores"
)

tabla = df.groupby(
    ["grupo_competencia", "modalidad_de_contratacion"]
)["recaudo_relativo"].agg(["count", "median"])

print(tabla.round(2))


# %% 8. Guardar la muestra con competencia

competencia.to_csv(
    "datos/M2_muestra_competitiva.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Muestra competitiva guardada")
print("Observaciones:", len(competencia))

