
# 21_simulacion_subastas_M2.py
# Proyecto M2 - Microeconomia II
# Universidad Nacional de Colombia

import numpy as np
import pandas as pd

# ============================================================
# 1. PARAMETROS DE LA SIMULACION
# ============================================================

rng = np.random.default_rng(42)

n_simulaciones = 100000

valor_minimo = 0
valor_maximo = 100

numero_postores = [1, 2, 5]


# ============================================================
# 2. GENERACION DE VALORACIONES PRIVADAS
# ============================================================

valoraciones = rng.uniform(
    valor_minimo,
    valor_maximo,
    size=(n_simulaciones, 2)
)

print("Dimensiones:", valoraciones.shape)

print("\nPrimeras cinco subastas:")
print(valoraciones[:5].round(2))

print("\nValoracion promedio:")
print(valoraciones.mean())




# ============================================================
# 3. EXPERIMENTO A: EQUIVALENCIA DE INGRESOS
# ============================================================

resultados_a = []

valoraciones_por_n = {}

for n in numero_postores:

    # Generar valoraciones para cada numero de postores

    if n == 2:
        valores = valoraciones
    else:
        valores = rng.uniform(
            valor_minimo,
            valor_maximo,
            size=(n_simulaciones, n)
        )

    valoraciones_por_n[n] = valores

    # Sobre cerrado de primer precio

    pujas = ((n - 1) / n) * valores

    ingreso_sobre = pujas.max(axis=1)

    # Subasta de segundo precio

    valores_ordenados = np.sort(valores, axis=1)

    if n == 1:
        ingreso_subasta = np.zeros(n_simulaciones)
    else:
        ingreso_subasta = valores_ordenados[:, -2]

    # Ingreso esperado teorico

    ingreso_teorico = valor_maximo * (n - 1) / (n + 1)

    # Guardar resultados

    resultados_a.append({
        "postores": n,
        "sobre_cerrado": ingreso_sobre.mean(),
        "subasta": ingreso_subasta.mean(),
        "teoria": ingreso_teorico,
        "diferencia": (
            ingreso_sobre.mean()
            - ingreso_subasta.mean()
        )
    })

tabla_a = pd.DataFrame(resultados_a)

print("\nEXPERIMENTO A: EQUIVALENCIA DE INGRESOS")

print(tabla_a.round(4).to_string(index=False))


# ============================================================
# 4. EXPERIMENTO B: PRECIO DE RESERVA
# ============================================================

reserva = 20

resultados_b = []

for n in numero_postores:

    # Recuperar las valoraciones del experimento A

    valores = valoraciones_por_n[n]

    valores_ordenados = np.sort(valores, axis=1)

    valor_max = valores_ordenados[:, -1]

    # Determinar en cuales subastas se vende el bien

    venta = valor_max >= reserva

    # Inicializar los ingresos en cero

    ingreso_sobre = np.zeros(n_simulaciones)

    ingreso_subasta = np.zeros(n_simulaciones)

    # Sobre cerrado de primer precio con reserva

    v = valor_max[venta]

    ingreso_sobre[venta] = (
        ((n - 1) / n) * v
        + reserva**n / (n * v**(n - 1))
    )

    # Subasta de segundo precio con reserva

    if n == 1:

        ingreso_subasta[venta] = reserva

    else:

        segunda_valoracion = valores_ordenados[:, -2]

        ingreso_subasta[venta] = np.maximum(
            reserva,
            segunda_valoracion[venta]
        )

    # Guardar los resultados

    resultados_b.append({
        "postores": n,
        "sobre_cerrado": ingreso_sobre.mean(),
        "subasta": ingreso_subasta.mean(),
        "diferencia": (
            ingreso_sobre.mean()
            - ingreso_subasta.mean()
        ),
        "ventas_pct": venta.mean() * 100
    })

tabla_b = pd.DataFrame(resultados_b)

print("\nEXPERIMENTO B: PRECIO DE RESERVA")

print(tabla_b.round(4).to_string(index=False))


# ============================================================
# 5. EXPERIMENTO C: AVERSION AL RIESGO
# ============================================================

alpha = 0.5

resultados_c = []

for n in numero_postores:

    # Recuperar las mismas valoraciones

    valores = valoraciones_por_n[n]

    valores_ordenados = np.sort(valores, axis=1)

    valor_max = valores_ordenados[:, -1]

    # Identificar las ventas efectivas

    venta = valor_max >= reserva

    ingreso_sobre = np.zeros(n_simulaciones)

    ingreso_subasta = np.zeros(n_simulaciones)

    # Parametro de la estrategia de equilibrio

    k = (n - 1) / alpha

    v = valor_max[venta]

    # Primer precio con aversion al riesgo

    ingreso_sobre[venta] = (
        (k / (k + 1)) * v
        + (reserva / (k + 1))
        * (reserva / v)**k
    )

    # Segundo precio: la estrategia no cambia

    if n == 1:

        ingreso_subasta[venta] = reserva

    else:

        segunda_valoracion = valores_ordenados[:, -2]

        ingreso_subasta[venta] = np.maximum(
            reserva,
            segunda_valoracion[venta]
        )

    # Guardar los resultados

    resultados_c.append({
        "postores": n,
        "sobre_cerrado": ingreso_sobre.mean(),
        "subasta": ingreso_subasta.mean(),
        "diferencia": (
            ingreso_sobre.mean()
            - ingreso_subasta.mean()
        ),
        "ventas_pct": venta.mean() * 100
    })

tabla_c = pd.DataFrame(resultados_c)

print("\nEXPERIMENTO C: AVERSION AL RIESGO")

print(tabla_c.round(4).to_string(index=False))


# ============================================================
# 6. EXPORTACION DE RESULTADOS
# ============================================================

from pathlib import Path

# Identificar la carpeta principal del proyecto

raiz = Path(__file__).resolve().parent.parent

# Crear una carpeta para los resultados finales

ruta_resultados = raiz / "resultados_M2"

ruta_resultados.mkdir(exist_ok=True)

# Identificar cada experimento

tabla_a["experimento"] = "A - Modelo clasico"

tabla_b["experimento"] = "B - Precio de reserva"

tabla_c["experimento"] = "C - Aversion al riesgo"

# Unir las tres tablas

tabla_simulaciones = pd.concat(
    [tabla_a, tabla_b, tabla_c],
    ignore_index=True
)

# Exportar los resultados

tabla_simulaciones.to_csv(
    ruta_resultados / "M2_resultados_simulacion.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nRESULTADOS CONSOLIDADOS")

print(tabla_simulaciones.round(4).to_string(index=False))

print("\nResultados guardados en:")

print(ruta_resultados)

print("\nSIMULACION FINALIZADA")
