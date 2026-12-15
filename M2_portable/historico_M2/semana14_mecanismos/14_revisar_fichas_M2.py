"""Incorpora las fichas públicas descargadas el 13/12/2026; no sustituye actas.
Ejecutar desde la raíz del proyecto. Conserva todas las columnas de v7.
"""
from pathlib import Path
import pandas as pd

# Datos transcritos de las fichas: página 1 (estimado), 2 (ofertas y
# adjudicación), y sección Sobre 2 (unidades). None = no confirmado.
# id, sufijo archivo, estimado, adjudicado, recibidas, admitidas visibles,
# rechazadas visibles, pendientes visibles, unidad, suma rubros, nota
filas = [
('CO1.REQ.4679188','',21102999,62000000,5,3,2,0,'1 UN: conjunto de vehículos y motocicletas',21102999,'Tres ofertas admitidas; falta acta de etapa final. Recuperación provisional por comparabilidad aparente y admisión visible.'),
('CO1.REQ.2139832',' (1)',15978463.2,17535060,4,0,0,4,'36798 kg a 428.40 y 300 kg a 714',15978463.2,'Base total reconstruida; verificar cantidades adjudicadas y habilitación.'),
('CO1.REQ.7050614',' (2)',16871225,19848500,4,0,0,4,'27335 kg y 1020 kg a 595',16871225,'Base total reconstruida; verificar cantidades adjudicadas y habilitación.'),
('CO1.REQ.3048351',' (3)',29020554,191000000,3,0,0,3,'1 UN: lote de vehículos',29020554,'VRA alto no implica error; verificar adjudicación y habilitación; ficha muestra publicación de lista en 2025 para ofertas de 2022.'),
('CO1.REQ.1590906',' (4)',5187638,7500000,2,0,0,2,'2 rubros de 1 UN: vehículos y repuestos',5187638,'La ficha clasifica el contrato como venta inmuebles pese al objeto de chatarra; verificar alcance adjudicado y habilitación.'),
('CO1.REQ.2134556',' (5)',37184665,40050000,2,0,0,2,'3 rubros de 1 UN: luminarias, vehículos/maquinaria, computadores/mobiliario',37184665,'Conservar provisionalmente; confirmar adjudicación de los tres rubros y habilitación.'),
('CO1.REQ.2312001',' (6)',570000,2800000,3,0,0,3,'1 UN: lote de bienes obsoletos',570000,'Conservar provisionalmente; verificar habilitación y precio inicial ante estado contractual modificado.'),
('CO1.REQ.9492237',' (7)',22470827.49,22797440,2,0,1,1,'35621 kg a 630.83',22470795.43,'Una oferta rechazada y otra pendiente en ficha; no confirmar número habilitado. Diferencia de 32.06 COP entre suma de rubros visibles y total; verificar precisión y alcance.'),
('CO1.REQ.5398927',' (8)',13012055,14387500,2,0,0,2,'27875 kg y 900 kg a 452.20',13012055,'Base total reconstruida; verificar cantidades adjudicadas y habilitación.'),
]
cols=['id_del_proceso','sufijo','precio_estimado_ficha_v8','adjudicacion_ficha_v8','ofertas_recibidas_ficha_v8','admitidas_visibles_ficha_v8','rechazadas_visibles_ficha_v8','pendientes_visibles_ficha_v8','unidad_ficha_v8','suma_rubros_base_ficha_v8','observacion_ficha_v8']
r=pd.DataFrame(filas,columns=cols)
r['fuente_ficha_v8']='13_12_2026'+r.pop('sufijo')+'.pdf'
r['vra_ficha_indicativo_v8']=100*r.adjudicacion_ficha_v8/r.precio_estimado_ficha_v8
r['diferencia_rubros_base_ficha_v8']=r.precio_estimado_ficha_v8-r.suma_rubros_base_ficha_v8
r['estado_revision_ficha_v8']='Validación parcial: ficha pública; acta pendiente'
r['admitidos_confirmados_ficha_v8']=r.admitidas_visibles_ficha_v8.where(r.pendientes_visibles_ficha_v8.eq(0))
assert (r.ofertas_recibidas_ficha_v8==r.admitidas_visibles_ficha_v8+r.rechazadas_visibles_ficha_v8+r.pendientes_visibles_ficha_v8).all()
carpeta=Path('datos') if Path('datos/M2_bitacora_integrada_v7.csv').exists() else Path('.')
b=pd.read_csv(carpeta/'M2_bitacora_integrada_v7.csv')
assert len(b)==180 and b.id_del_proceso.is_unique and r.id_del_proceso.isin(b.id_del_proceso).all()
d=b.merge(r,on='id_del_proceso',how='left',validate='one_to_one',sort=False)
assert d[b.columns].equals(b)
d['muestra_provisional_v8']=d.muestra_provisional_v7 | d.id_del_proceso.eq('CO1.REQ.4679188')
# No añadir Amagá al filtro de etapa final hasta revisar su acta.
d['muestra_sensibilidad_etapa_final_v8']=d.muestra_sensibilidad_etapa_final_v7
assert d.muestra_provisional_v8.sum()==84
assert (d.loc[d.fuente_ficha_v8.notna(),'adjudicacion_ficha_v8']==d.loc[d.fuente_ficha_v8.notna(),'valor_total_adjudicacion']).all()
d.to_csv(carpeta/'M2_bitacora_integrada_v8.csv',index=False,encoding='utf-8-sig')
print(d[d.muestra_provisional_v8].groupby(['grupo_economico','modalidad_de_contratacion']).size())
print('Total provisional:',d.muestra_provisional_v8.sum())
