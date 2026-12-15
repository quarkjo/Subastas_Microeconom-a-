
import pandas as pd
from pathlib import Path


# ============================================================
# 1. CARGAR LAS BASES DE DATOS
# ============================================================

ruta_datos = Path("datos")

base = pd.read_csv(
    ruta_datos / "M2_base_analisis_v12.csv"
)

bitacora = pd.read_csv(
    ruta_datos / "M2_bitacora_integrada_v12.csv",
    low_memory=False
)


# ============================================================
# 2. VALIDAR LAS BASES
# ============================================================

print("\nVALIDACION DE LAS BASES")

print("Dimensiones base:", base.shape)
print("Dimensiones bitácora:", bitacora.shape)

print(
    "Duplicados base:",
    base["id_del_proceso"].duplicated().sum()
)

print(
    "Duplicados bitácora:",
    bitacora["id_del_proceso"].duplicated().sum()
)

print(
    "VRA faltantes:",
    base["vra_analisis_pct"].isna().sum()
)


# ============================================================
# 3. ESTADISTICA DESCRIPTIVA POR MODALIDAD
# ============================================================

resumen_modalidad = base.groupby(
    "modalidad_de_contratacion"
)["vra_analisis_pct"].agg(
    observaciones="count",
    media="mean",
    mediana="median",
    minimo="min",
    maximo="max"
)

print("\nRESULTADOS POR MODALIDAD")
print(resumen_modalidad.round(2).to_string())


# ============================================================
# 4. ESTADISTICA DESCRIPTIVA POR TIPO DE BIEN Y MODALIDAD
# ============================================================

resumen_bienes = base.groupby(
    ["grupo_economico", "modalidad_de_contratacion"]
)["vra_analisis_pct"].agg(
    observaciones="count",
    media="mean",
    mediana="median",
    minimo="min",
    maximo="max"
)

print("\nRESULTADOS POR TIPO DE BIEN")
print(resumen_bienes.round(2).to_string())


# ============================================================
# 5. ANALISIS DE SENSIBILIDAD
# ============================================================

# 5.1. Muestra original de 180 procedimientos

resumen_original = bitacora.groupby(
    ["grupo_economico", "modalidad_de_contratacion"]
)["vra_original_conservado"].agg(
    observaciones="count",
    mediana="median"
)

print("\nMUESTRA ORIGINAL - 180 OBSERVACIONES")
print(resumen_original.round(2).to_string())


# 5.2. Muestra de sensibilidad por etapa final

sensibilidad = bitacora[
    bitacora["muestra_sensibilidad_etapa_final_v12"] == True
].copy()

resumen_sensibilidad = sensibilidad.groupby(
    ["grupo_economico", "modalidad_de_contratacion"]
)["vra_analisis_pct"].agg(
    observaciones="count",
    mediana="median"
)

print("\nMUESTRA DE SENSIBILIDAD - 74 OBSERVACIONES")
print(resumen_sensibilidad.round(2).to_string())


# ============================================================
# 6. SENSIBILIDAD SIN FILTRO DIRECTO SOBRE EL VRA
# ============================================================

sensibilidad_contractual = bitacora[
    (~bitacora["alerta_diferencia_monetaria"]) &
    (~bitacora["alerta_estado_contractual"]) &
    (~bitacora["alerta_contratos_multiples"]) &
    (~bitacora["multiples_lotes"]) &
    (~bitacora["habilitados_documentados"].lt(2))
].copy()

print("\nSENSIBILIDAD CONTRACTUAL")

print(
    "Observaciones:",
    len(sensibilidad_contractual)
)

print(
    "Observaciones con VRA inferior a 100:",
    sensibilidad_contractual["vra_analisis_pct"].lt(100).sum()
)

resumen_contractual = sensibilidad_contractual.groupby(
    ["grupo_economico", "modalidad_de_contratacion"]
)["vra_analisis_pct"].agg(
    observaciones="count",
    media="mean",
    mediana="median"
)

print(resumen_contractual.round(2).to_string())


# ============================================================
# 7. ANALISIS DE LA COMPETENCIA
# ============================================================

# 7.1. Recuperar la base anterior al filtro de competencia

base_competencia = pd.read_csv(
    ruta_datos / "M2_secop_limpio.csv"
)

# 7.2. Convertir las fechas

base_competencia["anio"] = pd.to_datetime(
    base_competencia["fecha_de_publicacion_del"]
).dt.year

# 7.3. Seleccionar el periodo de investigacion

base_competencia = base_competencia[
    base_competencia["anio"].between(2020, 2026)
].copy()

# 7.4. Clasificar por numero de proveedores registrados

base_competencia["grupo_competencia"] = pd.cut(
    base_competencia["proveedores_unicos_con"],
    bins=[-1, 0, 1, float("inf")],
    labels=[
        "0 registrados",
        "1 registrado",
        "2 o mas registrados"
    ]
)

# 7.5. Comparacion general por competencia

resumen_competencia = base_competencia.groupby(
    "grupo_competencia",
    observed=True
)["recaudo_relativo"].agg(
    observaciones="count",
    mediana="median"
)

print("\nRESULTADOS POR COMPETENCIA")
print(resumen_competencia.round(2).to_string())

# 7.6. Comparacion por competencia y modalidad

resumen_competencia_modalidad = base_competencia.groupby(
    ["grupo_competencia", "modalidad_de_contratacion"],
    observed=True
)["recaudo_relativo"].agg(
    observaciones="count",
    mediana="median"
)

print("\nCOMPETENCIA POR MODALIDAD")
print(resumen_competencia_modalidad.round(2).to_string())


print("\nANALISIS DESCRIPTIVO FINALIZADO")

