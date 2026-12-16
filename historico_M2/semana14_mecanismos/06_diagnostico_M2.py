import pandas as pd

# Cargar la base que ya descargamos
df = pd.read_csv("datos/M2_secop_limpio.csv")

# Mostrar todas las columnas
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
pd.set_option("display.max_colwidth", 100)

# Estadisticas completas
print("\nESTADISTICAS GENERALES:")

print(
    df.groupby("modalidad_de_contratacion")
    ["recaudo_relativo"]
    .describe()
    .round(2)
    .to_string()
)

# Identificar los casos extremos
columnas = [
    "id_del_proceso",
    "nombre_del_procedimiento",
    "precio_base",
    "valor_total_adjudicacion",
    "recaudo_relativo"
]

for modalidad, grupo in df.groupby(
    "modalidad_de_contratacion"
):
    print("\nMODALIDAD:", modalidad)

    print("\nCINCO VALORES MAS ALTOS:")
    print(
        grupo.nlargest(5, "recaudo_relativo")
        [columnas].to_string(index=False)
    )

    print("\nCINCO VALORES MAS BAJOS:")
    print(
        grupo.nsmallest(5, "recaudo_relativo")
        [columnas].to_string(index=False)
    )

# Examinar numero de participantes
print("\nNUMERO DE PROVEEDORES:")

df["proveedores_unicos_con"] = pd.to_numeric(
    df["proveedores_unicos_con"],
    errors="coerce"
)

print(
    df.groupby("modalidad_de_contratacion")
    ["proveedores_unicos_con"]
    .describe()
    .round(2)
    .to_string()
)

# Determinar periodo de estudio
fechas = pd.to_datetime(
    df["fecha_de_publicacion_del"],
    errors="coerce"
)

print("\nPERIODO DISPONIBLE:")
print("Inicio:", fechas.min())
print("Final:", fechas.max())
# %% Analisis de sensibilidad de la muestra

print("\nANALISIS DE SENSIBILIDAD:")

for inferior, superior in [
    (50, 500),
    (80, 300),
    (100, 200)
]:
    muestra = df[
        df["recaudo_relativo"].between(
            inferior, superior
        )
    ]

    print(f"\nINTERVALO: {inferior}% - {superior}%")

    print(
        muestra.groupby("modalidad_de_contratacion")
        ["recaudo_relativo"]
        .agg(["count", "mean", "median", "std"])
        .round(2)
        .to_string()
    )

# Comparar categorias comunes
print("\nCATEGORIAS COMUNES:")

categorias = pd.crosstab(
    df["codigo_principal_de_categoria"],
    df["modalidad_de_contratacion"]
)

categorias = categorias[
    (categorias > 0).all(axis=1)
].copy()

categorias["Total"] = categorias.sum(axis=1)

print(
    categorias.sort_values(
        "Total", ascending=False
    ).to_string()
)

# Examinar todos los procesos de chatarra
chatarra = df[
    df["codigo_principal_de_categoria"]
    == "V1.11191600"
].copy()

columnas_revision = [
    "id_del_proceso",
    "nombre_del_procedimiento",
    "modalidad_de_contratacion",
    "entidad",
    "precio_base",
    "valor_total_adjudicacion",
    "recaudo_relativo",
    "proveedores_unicos_con"
]

chatarra[columnas_revision].sort_values(
    "recaudo_relativo"
).to_csv(
    "datos/M2_revision_chatarra.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nArchivo de revision de chatarra creado.")
