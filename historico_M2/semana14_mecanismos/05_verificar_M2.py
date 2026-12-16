import requests
import pandas as pd

url = "https://www.datos.gov.co/resource/p6dx-8zbt.json"

parametros = {
    "$select": "modalidad_de_contratacion, count(*) AS cantidad",
    "$where": "upper(modalidad_de_contratacion) like '%ENAJEN%'",
    "$group": "modalidad_de_contratacion",
    "$order": "cantidad DESC"
}

print("Consultando SECOP II...")

respuesta = requests.get(url, params=parametros, timeout=120)
respuesta.raise_for_status()

tabla = pd.DataFrame(respuesta.json())

print("\nRESULTADOS:")
print(tabla.to_string(index=False))
# %% Verificar observaciones con precios positivos

parametros = {
    "$select": "modalidad_de_contratacion, count(*) AS cantidad",
    "$where": """
        upper(modalidad_de_contratacion) like '%ENAJEN%'
        AND precio_base > 0
        AND valor_total_adjudicacion > 0
    """,
    "$group": "modalidad_de_contratacion"
}

respuesta = requests.get(url, params=parametros, timeout=120)
respuesta.raise_for_status()

print("\nPROCESOS CON PRECIOS POSITIVOS:")
print(pd.DataFrame(respuesta.json()).to_string(index=False))

# %% Verificar categorias y estados de los procesos

parametros = {
    "$select": """
        modalidad_de_contratacion,
        codigo_principal_de_categoria,
        estado_resumen,
        count(*) AS cantidad
    """,
    "$where": """
        upper(modalidad_de_contratacion) like '%ENAJEN%'
        AND precio_base > 0
        AND valor_total_adjudicacion > 0
    """,
    "$group": """
        modalidad_de_contratacion,
        codigo_principal_de_categoria,
        estado_resumen
    """,
    "$order": "cantidad DESC",
    "$limit": 30
}

respuesta = requests.get(
    url, params=parametros, timeout=120
)
respuesta.raise_for_status()

print("\nCATEGORIAS Y ESTADOS:")
print(pd.DataFrame(respuesta.json()).to_string(index=False))

# %% Descargar base de datos M2

parametros = {
    "$select": """
        id_del_proceso,
        nombre_del_procedimiento,
        modalidad_de_contratacion,
        codigo_principal_de_categoria,
        estado_resumen,
        entidad,
        departamento_entidad,
        fecha_de_publicacion_del,
        precio_base,
        valor_total_adjudicacion,
        proveedores_unicos_con
    """,
    "$where": """
        upper(modalidad_de_contratacion) like '%ENAJEN%'
    """,
    "$order": "id_del_proceso",
    "$limit": 5000
}

respuesta = requests.get(
    url, params=parametros, timeout=120
)
respuesta.raise_for_status()

df = pd.DataFrame(respuesta.json())

# Guardar datos originales
df.to_csv(
    "datos/M2_secop_original.csv",
    index=False,
    encoding="utf-8-sig"
)

# Convertir precios a formato numerico
for columna in ["precio_base", "valor_total_adjudicacion"]:
    df[columna] = pd.to_numeric(
        df[columna], errors="coerce"
    )

# Seleccionar procesos adjudicados
limpia = df[
    (df["estado_resumen"] == "Adjudicado")
    & (df["precio_base"] > 0)
    & (df["valor_total_adjudicacion"] > 0)
].copy()

# Calcular recaudo relativo
limpia["recaudo_relativo"] = (
    100 * limpia["valor_total_adjudicacion"]
    / limpia["precio_base"]
)

limpia.to_csv(
    "datos/M2_secop_limpio.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nBASE DESCARGADA:", len(df))
print("PROCESOS ADJUDICADOS CON PRECIOS POSITIVOS:", len(limpia))
print("IDs de proceso repetidos:",
      limpia["id_del_proceso"].duplicated().sum())

print("\nESTADISTICAS PRELIMINARES:")
print(
    limpia.groupby("modalidad_de_contratacion")
    ["recaudo_relativo"].describe().round(2)
)

print("\nRESULTADOS PARA CHATARRA:")
chatarra = limpia[
    limpia["codigo_principal_de_categoria"]
    == "V1.11191600"
]

print(
    chatarra.groupby("modalidad_de_contratacion")
    ["recaudo_relativo"].describe().round(2)
)
