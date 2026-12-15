"""Cierre documental intensivo M2. Ejecutar desde raíz o junto al CSV v11.
No consulta Internet. Las transcripciones provienen de los PDF revisados.
"""
from pathlib import Path
import pandas as pd

carpeta = Path('datos') if Path('datos/M2_bitacora_integrada_v11.csv').is_file() else Path('.')
original = pd.read_csv(carpeta / 'M2_bitacora_integrada_v11.csv')
df = original.copy(deep=True)
assert len(df) == 180 and df.id_del_proceso.is_unique

# Las decisiones conservan los filtros previos. No se confunde habilitación con lances.
registros = [
    dict(id='CO1.REQ.4679188', base=21102999, final=62000000, habilitados=3, incluir=True,
         estado='Precio base, adjudicación y habilitación documentados; ofertas individuales no verificadas',
         fuente='ESTUDIOS PREVIOS.pdf pp.2-4; INFORME DE EVALUACION FINAL.pdf p.4; INFORME DE EVALUACION PRELIMINAR.pdf pp.2-4; Resolución 1728 del 27/06/2023 (revisión v9)',
         nota='Seis vehículos en un lote; precio único como criterio de selección. Estudios previos prevén una oferta cerrada; ejecución de etapas económicas no confirmada. No se verifica pago ni homologación tributaria explícita.',
         unidad='Total del lote de seis vehículos'),
    dict(id='CO1.REQ.7169928', base=5287162, final=24790491.30, habilitados=2, incluir=True,
         estado='Reserva, adjudicación y participación documentadas; IVA pendiente',
         fuente='7 PLIEGO DE CONDICIONES DEFINITIVO SAEBS-042-BAS2_241114_175014.pdf pp.91,101,104; fuentes v11',
         nota='Precio mínimo para totalidad de ítems. Depósito de 20% antes de IVA confirma base sin IVA; resolución no desglosa IVA del precio final. No corregir IVA sin evidencia. 58 lances de dos compradores; inicio 5459970 distinto de reserva.',
         unidad='Total de ítems; base antes de IVA'),
    dict(id='CO1.REQ.5094760', base=199583420, final=276000000, habilitados=3, incluir=False,
         estado='Presupuesto confirmado; comparabilidad del agregado no demostrada',
         fuente='PROYECTO PLIEGO DE CONDICIONES INV-SA-012-2023 VENTA INSERVIBLES.pdf pp.5,10,12-13,28-30; ADENDA 01 PROCESO INV-SA-0012-2023.PDF pp.1-2; Resolución 262-2023 (revisión v10)',
         nota='Adenda corrige presupuesto a 199583420 IVA incluido. Precio inicial de lances 203973740 no es denominador. Cantidades proyectadas, pagos por pesaje y precio unitario; falta comprobar que precio final represente misma canasta y ponderaciones. Ratio solo indicativo.',
         unidad='Proyección de ventas por kg y entregas parciales'),
]
df['muestra_provisional_v12'] = df.muestra_provisional_v11.copy()
df['muestra_sensibilidad_etapa_final_v12'] = df.muestra_sensibilidad_etapa_final_v11.copy()
for c in ['base','final','habilitados','estado','fuente','nota','unidad']:
    df[c+'_v12'] = pd.Series([None]*len(df),dtype=object)
df['vra_documental_indicativo_v12'] = float('nan')
for r in registros:
    m = df.id_del_proceso.eq(r['id'])
    assert m.sum() == 1
    for c in ['base','final','habilitados','estado','fuente','nota','unidad']:
        df.loc[m,c+'_v12'] = r[c]
    df.loc[m,'muestra_provisional_v12'] = r['incluir']
    df.loc[m,'vra_documental_indicativo_v12'] = 100*r['final']/r['base']

# Mantener la métrica registrada para todos los procedimientos, también en las sensibilidades.
# Las transcripciones documentales quedan aparte; no mezclar bases netas y brutas.
df['vra_analisis_pct'] = 100*df.valor_total_adjudicacion/df.precio_base
assert (df.vra_analisis_pct-df.recaudo_relativo).abs().max() < 1e-6
# Recuperar conteos de habilitados documentados disponibles, sin imputar los desconocidos.
cols_h = ['habilitados_v12','habilitados_v11','habilitados_v10','habilitados_doc_v9','habilitados_doc_v7','habilitados_doc_v6','habilitados_doc_v5']
df['habilitados_documentados'] = df[cols_h].apply(pd.to_numeric,errors='coerce').bfill(axis=1).iloc[:,0]
# Indicador de presencia de una revisión, NO certificación integral.
cols_fuentes = ['fuente_v12','fuente_v11','fuente_v10','fuentes_doc_v9','fuente_ficha_v8','fuentes_pdf_v7','fuentes_pdf_v6','fuentes_pdf_v5']
df['tiene_fuente_revision'] = df[cols_fuentes].notna().any(axis=1)
# Sensibilidad adicional: no asumir que los casos sin auditoría tienen competencia confirmada.
df['muestra_habilitacion_documentada_v12'] = df.muestra_provisional_v12 & df.habilitados_documentados.ge(2)
assert not (df.muestra_sensibilidad_etapa_final_v12 & ~df.muestra_provisional_v12).any()
pd.testing.assert_frame_equal(df[original.columns],original)
assert df.muestra_provisional_v12.sum()==79
assert df.muestra_sensibilidad_etapa_final_v12.sum()==74
assert not (df.muestra_provisional_v12 & df.habilitados_documentados.lt(2)).any()

df.to_csv(carpeta/'M2_bitacora_integrada_v12.csv',index=False,encoding='utf-8-sig')
# Exportación ligera para análisis, preservando el vínculo por id_del_proceso.
cols = ['id_del_proceso','referencia_del_proceso','entidad','departamento_entidad','fecha_de_publicacion_del','modalidad_de_contratacion','grupo_economico','subgrupo_economico','precio_base','valor_total_adjudicacion','vra_analisis_pct','proveedores_unicos_con','habilitados_documentados','tiene_fuente_revision','muestra_sensibilidad_etapa_final_v12','muestra_habilitacion_documentada_v12','estado_v12','nota_v12','enlace_expediente']
m = df.loc[df.muestra_provisional_v12,cols].copy()
m.to_csv(carpeta/'M2_base_analisis_v12.csv',index=False,encoding='utf-8-sig')
print('Registros:',len(df),'Muestra provisional:',len(m))
print('Sensibilidad etapa final:',int(df.muestra_sensibilidad_etapa_final_v12.sum()))
print('Habilitación documentada >=2:',int(df.muestra_habilitacion_documentada_v12.sum()))
print(pd.crosstab(m.grupo_economico,m.modalidad_de_contratacion,margins=True))
print('VRA < 100 en los 180:',int(df.vra_analisis_pct.lt(100).sum()),'incluidos:',int(m.vra_analisis_pct.lt(100).sum()))
