"""Tablas y validación de la reproducción histórica. Sin inferencia definitiva."""
from pathlib import Path
import pandas as pd
import numpy as np

RAIZ=Path(__file__).resolve().parents[1]
DATOS=RAIZ/'datos'
OUT=RAIZ/'resultados'
MOD='modalidad_de_contratacion'
original=pd.read_csv(DATOS/'M2_secop_original.csv')
ref=pd.read_csv(DATOS/'M2_secop_limpio.csv').sort_values('id_del_proceso').reset_index(drop=True)
df=pd.read_csv(OUT/'reproduccion_2026_12_07'/'M2_secop_limpio.csv').sort_values('id_del_proceso').reset_index(drop=True)
assert len(original)==1430 and not original.id_del_proceso.duplicated().any()
assert len(df)==350 and not df.id_del_proceso.duplicated().any()
pd.testing.assert_series_equal(ref.id_del_proceso,df.id_del_proceso)
np.testing.assert_allclose(ref.recaudo_relativo,df.recaudo_relativo)
ch=pd.read_csv(DATOS/'M2_revision_chatarra.csv')
regen=pd.read_csv(OUT/'reproduccion_2026_12_07'/'M2_revision_chatarra.csv')
assert len(ch)==len(regen)==61 and set(ch.id_del_proceso)==set(regen.id_del_proceso)
fechas=pd.to_datetime(df.fecha_de_publicacion_del,format='mixed',errors='coerce')
periodo=df.loc[fechas.dt.year.between(2020,2026)].copy()
res=[]
for nombre,base in [('Histórica',df),('2020–2026',periodo)]:
    for m,g in base.groupby(MOD):
        res.append({'muestra':nombre,'modalidad':m,'n':len(g),'media':g.recaudo_relativo.mean(),'mediana':g.recaudo_relativo.median()})
pd.DataFrame(res).to_csv(OUT/'estadisticas_preliminares.csv',index=False,float_format='%.6f')
cat=pd.crosstab(periodo.codigo_principal_de_categoria,periodo[MOD]); comunes=cat[(cat>0).all(axis=1)]
comunes.to_csv(OUT/'categorias_comunes_2020_2026.csv')
print('Verificación histórica correcta: 1430 registros, 350 adjudicados, 61 categoría principal.')
print('Periodo propuesto:',len(periodo),'| categorías comunes:',int(comunes.to_numpy().sum()))
print(pd.DataFrame(res).round(2).to_string(index=False))
