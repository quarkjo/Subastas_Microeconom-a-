"""Subastas ideales: valores privados U(0,100), neutrales al riesgo, sin reserva.
Simulación propia, inspirada en el ejercicio 01 de la semana 14 del curso.
No representa datos colombianos ni el sobre cerrado institucional exacto.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(2026)
filas = []
for n in range(2, 13):
    v = np.sort(rng.uniform(0, 100, size=(100_000, n)), axis=1)
    filas.append((n, 100*(n-1)/(n+1), (v[:, -1]*(n-1)/n).mean(), v[:, -2].mean()))
df = pd.DataFrame(filas, columns=['postores', 'teoria', 'primer_precio', 'segundo_precio'])
df.to_csv(RAIZ/'resultados'/'simulacion_teorica.csv', index=False, float_format='%.6f')
fig, ax = plt.subplots(figsize=(8.6,4.9), layout='constrained')
ax.plot(df.postores, df.teoria, color='#233e54', lw=2, label='Predicción analítica')
ax.scatter(df.postores, df.primer_precio, marker='o', facecolors='none', edgecolors='#137c80', s=55, label='Primer precio (simulación)')
ax.scatter(df.postores, df.segundo_precio, marker='+', color='#b27428', s=55, label='Segundo precio (simulación)')
ax.set(xlabel='Número de postores', ylabel='Ingreso esperado (unidades monetarias)', xticks=list(range(2,13)), ylim=(0,100))
ax.set_title('Equivalencia de ingresos en subastas ideales', loc='left', fontweight='bold')
ax.grid(axis='y', alpha=.2); ax.spines[['top','right']].set_visible(False)
ax.legend(loc='lower right', frameon=False)
fig.text(.12,.01,'Valores U(0,100); sin reserva; 100.000 simulaciones por n; semilla 2026.', fontsize=8, color='#495663')
fig.savefig(RAIZ/'figuras'/'equivalencia_teorica.png', dpi=170, bbox_inches='tight', pad_inches=.2)
print(df.round(3).to_string(index=False))
