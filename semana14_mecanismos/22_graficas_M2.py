
# 22_graficas_M2.py
# Proyecto M2 - Microeconomia II
# Universidad Nacional de Colombia

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# ============================================================
# 1. RUTAS DEL PROYECTO
# ============================================================

raiz = Path(__file__).resolve().parent.parent

ruta_datos = raiz / "datos"

ruta_figuras = raiz / "figuras" / "M2"

ruta_figuras.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. FIGURA 1: COMPETENCIA Y PRECIO DE ADJUDICACION
# ============================================================

base_competencia = pd.read_csv(
    ruta_datos / "M2_secop_limpio.csv"
)

base_competencia["anio"] = pd.to_datetime(
    base_competencia["fecha_de_publicacion_del"]
).dt.year

base_competencia = base_competencia[
    base_competencia["anio"].between(2020, 2026)
].copy()

base_competencia["grupo_competencia"] = pd.cut(
    base_competencia["proveedores_unicos_con"],
    bins=[-1, 0, 1, float("inf")],
    labels=[
        "0 registrados",
        "1 registrado",
        "2 o mas registrados"
    ]
)

# Calcular las medianas

tabla_competencia = base_competencia.groupby(
    ["grupo_competencia", "modalidad_de_contratacion"],
    observed=True
)["recaudo_relativo"].median().unstack()

# Calcular el incremento respecto al precio base

incremento = tabla_competencia - 100

incremento = incremento.rename(columns={
    "Enajenación de bienes con sobre cerrado":
        "Sobre cerrado",
    "Enajenación de bienes con subasta":
        "Subasta ascendente"
})

incremento = incremento[
    ["Sobre cerrado", "Subasta ascendente"]
]

# Construir la grafica

ax = incremento.plot(
    kind="bar",
    figsize=(9, 5),
    color=["#D49A51", "#548BA5"],
    width=0.65
)

ax.set_title(
    "Competencia y precio de adjudicación"
)

ax.set_ylabel(
    "Incremento mediano respecto al precio base (%)"
)

ax.set_xlabel("Número de proveedores registrados")

ax.axhline(0, color="black", linewidth=0.8)

ax.set_xticklabels(  
ax.set_xticklabels(
    [
        "0 registrados\n(n = 15)",
        "1 registrado\n(n = 131)",
        "2 o más\n(n = 180)"
    ],
    rotation=0
)

)

ax.legend(title="Modalidad")

# Mostrar los valores sobre las barras

for barras in ax.containers:
    ax.bar_label(barras, fmt="%.2f", padding=3)

ax.margins(y=0.15)

plt.figtext(
    0.5, 0.01,
    "Fuente: elaboración propia con datos SECOP II, "
    "2020-2026. N = 326.",
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.05, 1, 1])

plt.savefig(
    ruta_figuras / "01_competencia.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Figura 1 guardada correctamente.")


# ============================================================
# 3. FIGURA 2: COMPARACION POR TIPO DE BIEN
# ============================================================

base = pd.read_csv(
    ruta_datos / "M2_base_analisis_v12.csv"
)

# Calcular las medianas por grupo economico

tabla_bienes = base.groupby(
    ["grupo_economico", "modalidad_de_contratacion"]
)["vra_analisis_pct"].median().unstack()

# Incorporar el resultado general

tabla_bienes.loc["General"] = base.groupby(
    "modalidad_de_contratacion"
)["vra_analisis_pct"].median()

# Simplificar los nombres

tabla_bienes = tabla_bienes.rename(columns={
    "Enajenación de bienes con sobre cerrado":
        "Sobre cerrado",
    "Enajenación de bienes con subasta":
        "Subasta ascendente"
})

tabla_bienes = tabla_bienes[
    ["Sobre cerrado", "Subasta ascendente"]
]

# Crear dos paneles

fig, ejes = plt.subplots(
    1, 2,
    figsize=(12, 5),
    gridspec_kw={"width_ratios": [2, 1]}
)

colores = ["#D49A51", "#548BA5"]

# Panel A: General, uso directo e indeterminado

tabla_bienes.loc[
    ["General", "Uso directo potencial", "Indeterminado"]
].plot(
    kind="bar",
    ax=ejes[0],
    color=colores,
    width=0.65
)

ejes[0].set_title("A. General y otros grupos")

ejes[0].set_xticklabels(
    [
        "General\n(n = 79)",
        "Uso directo\n(n = 37)",
        "Indeterminado\n(n = 34)"
    ],
    rotation=0
)

ejes[0].set_ylabel("Mediana del VRA (%)")


# Panel B: Reventa

tabla_bienes.loc[
    ["Reventa o aprovechamiento"]
].plot(
    kind="bar",
    ax=ejes[1],
    color=colores,
    width=0.65
)

ejes[1].set_title("B. Reventa")

ejes[1].set_xticklabels(
    ["Reventa\n(n = 8; 4 por modalidad)"],
    rotation=0
)

ejes[1].set_ylabel("Mediana del VRA (%)")


# Ajustes comunes

for ax in ejes:

    ax.axhline(
        100,
        color="gray",
        linestyle="--",
        linewidth=1
    )

    ax.set_xlabel("")

    ax.set_ylim(bottom=0)

    for barras in ax.containers:
        ax.bar_label(
            barras,
            fmt="%.2f",
            padding=3,
            fontsize=9
        )

    ax.margins(y=0.20)

    ax.legend().remove()
    ejes[0].set_ylim(0, 140)
ejes[1].set_ylim(0, 480)


# Leyenda general

handles, labels = ejes[0].get_legend_handles_labels()

fig.legend(
    handles,
    labels,
    loc="upper center",
    bbox_to_anchor=(0.5, 0.92),
    ncol=2
)

fig.suptitle(
    "Mediana del VRA por modalidad y tipo de bien",
    fontsize=15
)

fig.text(
    0.5, 0.02,
    "Fuente: SECOP II, muestra depurada v12. N = 79. "
    "Los paneles tienen escalas diferentes.",
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.08, 1, 0.84])

plt.savefig(
    ruta_figuras / "02_modalidades_bienes.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Figura 2 guardada correctamente.")



# ============================================================
# 4. FIGURA 3: ANALISIS DE SENSIBILIDAD
# ============================================================

bitacora = pd.read_csv(
    ruta_datos / "M2_bitacora_integrada_v12.csv",
    low_memory=False
)

sensibilidad = bitacora[
    bitacora["muestra_sensibilidad_etapa_final_v12"] == True
].copy()

sensibilidad_contractual = bitacora[
    (~bitacora["alerta_diferencia_monetaria"]) &
    (~bitacora["alerta_estado_contractual"]) &
    (~bitacora["alerta_contratos_multiples"]) &
    (~bitacora["multiples_lotes"]) &
    (~bitacora["habilitados_documentados"].lt(2))
].copy()

# Definir las cuatro muestras

muestras = [
    ("Original", bitacora, "vra_original_conservado"),
    ("Depurada", base, "vra_analisis_pct"),
    ("Etapa final", sensibilidad, "vra_analisis_pct"),
    ("Contractual", sensibilidad_contractual, "vra_analisis_pct")
]

resultados_sensibilidad = []

# Calcular las diferencias de medianas

for nombre, datos, variable in muestras:

    medianas = datos.groupby(
        ["grupo_economico", "modalidad_de_contratacion"]
    )[variable].median().unstack()

    diferencia = (
        medianas["Enajenación de bienes con sobre cerrado"]
        - medianas["Enajenación de bienes con subasta"]
    )

    diferencia.name = nombre

    resultados_sensibilidad.append(diferencia)

tabla_sensibilidad = pd.DataFrame(
    resultados_sensibilidad
)

# Construir los dos paneles

fig, ejes = plt.subplots(
    1, 2,
    figsize=(13, 5.5)
)

# Panel A

tabla_sensibilidad[
    ["Uso directo potencial", "Indeterminado"]
].plot(
    kind="bar",
    ax=ejes[0],
    color=["#548BA5", "#999999"],
    width=0.65
)

ejes[0].set_title("A. Uso directo e indeterminados")

ejes[0].set_xticklabels(
    ["Original", "Depurada", "Etapa final", "Contractual"],
    rotation=0
)

ejes[0].legend(
    ["Uso directo", "Indeterminado"]
)

ejes[0].set_ylim(-15, 15)

# Panel B

tabla_sensibilidad[
    "Reventa o aprovechamiento"
].plot(
    kind="bar",
    ax=ejes[1],
    color="#777777",
    width=0.55
)

ejes[1].set_title("B. Reventa")

ejes[1].set_xticklabels(
    [
        "Original\n(n = 71)",
        "Depurada\n(n = 8)",
        "Etapa final\n(n = 3)",
        "Contractual\n(n = 30)"
    ],
    rotation=0
)

ejes[1].set_ylim(-150, 420)

# Ajustes comunes

for ax in ejes:

    ax.axhline(0, color="black", linewidth=0.9)

    ax.set_ylabel("Diferencia de medianas (p.p.)")

    ax.set_xlabel("")

    for barras in ax.containers:
        ax.bar_label(
            barras,
            fmt="%.2f",
            padding=3,
            fontsize=9
        )

fig.suptitle(
    "Sensibilidad de los resultados a la depuración",
    fontsize=15
)

fig.text(
    0.5, 0.055,
    "Positivo: favorece al sobre cerrado. "
    "Negativo: favorece a la subasta.",
    ha="center",
    fontsize=9
)

fig.text(
    0.5, 0.02,
    "Fuente: elaboración propia con datos SECOP II. "
    "Los paneles tienen escalas diferentes.",
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.12, 1, 0.92])

plt.savefig(
    ruta_figuras / "03_sensibilidad.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Figura 3 guardada correctamente.")


# ============================================================
# 5. FIGURA 4: SIMULACIONES MICROECONOMICAS
# ============================================================

ruta_resultados = raiz / "resultados_M2"

simulaciones = pd.read_csv(
    ruta_resultados / "M2_resultados_simulacion.csv"
)

# Definir los experimentos

experimentos = [
    ("A - Modelo clasico",
     "A. Modelo clásico\nSin reserva"),

    ("B - Precio de reserva",
     "B. Neutralidad al riesgo\nReserva = 20"),

    ("C - Aversion al riesgo",
     "C. Aversión al riesgo\nReserva = 20; α = 0,5")
]

# Crear tres paneles con la misma escala

fig, ejes = plt.subplots(
    1, 3,
    figsize=(14, 5.5),
    sharey=True
)

colores = ["#D49A51", "#548BA5"]

for ax, (experimento, titulo) in zip(ejes, experimentos):

    datos = simulaciones[
        simulaciones["experimento"] == experimento
    ].copy()

    datos = datos.sort_values("postores")

    tabla = datos.set_index("postores")[
        ["sobre_cerrado", "subasta"]
    ]

    tabla = tabla.rename(columns={
        "sobre_cerrado": "Sobre cerrado",
        "subasta": "Subasta ascendente"
    })

    tabla.plot(
        kind="bar",
        ax=ax,
        color=colores,
        width=0.7
    )

    ax.set_title(titulo, fontsize=11)

    ax.set_xlabel("Número de postores")

    ax.set_xticklabels(
        ["1", "2", "5"],
        rotation=0
    )

    ax.set_ylim(0, 85)

    for barras in ax.containers:
        ax.bar_label(
            barras,
            fmt="%.2f",
            padding=3,
            fontsize=9
        )

    ax.legend().remove()

    ax.grid(
        axis="y",
        alpha=0.15
    )

    ax.set_axisbelow(True)

# Etiqueta del eje vertical

ejes[0].set_ylabel(
    "Ingreso promedio del vendedor"
)

# Leyenda general

handles, labels = ejes[0].get_legend_handles_labels()

fig.legend(
    handles,
    labels,
    loc="upper center",
    bbox_to_anchor=(0.5, 0.91),
    ncol=2
)

fig.suptitle(
    "Equivalencia de ingresos, competencia y aversión al riesgo",
    fontsize=15
)

fig.text(
    0.5, 0.055,
    "Valoraciones privadas independientes U(0,100). "
    "100.000 simulaciones por escenario.",
    ha="center",
    fontsize=9
)

fig.text(
    0.5, 0.02,
    "Fuente: simulación propia. "
    "Ingresos en unidades monetarias hipotéticas; "
    "no corresponden a datos SECOP II.",
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.12, 1, 0.80])

plt.savefig(
    ruta_figuras / "04_simulaciones.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Figura 4 guardada correctamente.")

print("\nTODAS LAS FIGURAS GENERADAS")
print(ruta_figuras)
