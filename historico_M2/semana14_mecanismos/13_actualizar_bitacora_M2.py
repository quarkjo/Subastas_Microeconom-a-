"""Actualización documental v7. Ejecutar desde la raíz del proyecto.
Los datos documentales se transcribieron de las resoluciones y actas citadas.
No modifica la versión 6 ni los valores originales de SECOP.
"""
from pathlib import Path
import pandas as pd

carpeta = Path('datos') if Path('datos/M2_bitacora_integrada_v6.csv').exists() else Path(__file__).resolve().parent
base = pd.read_csv(carpeta / 'M2_bitacora_integrada_v6.csv')
assert len(base) == 180 and base.id_del_proceso.is_unique
resultado = base.copy()
for columna in base.columns:
    if columna.endswith('_v6'):
        resultado[columna[:-3] + '_v7'] = base[columna]
for columna in ['ofertas_recibidas_doc_v7', 'ofertas_economicas_admitidas_doc_v7', 'oferentes_etapa_final_doc_v7']:
    resultado[columna] = pd.Series(pd.NA, index=resultado.index, dtype='Int64')
for columna in ['estado_ejecucion_doc_v7','mecanismo_observado_doc_v7','alerta_elegibilidad_doc_v7']:
    resultado[columna] = ''
resultado['muestra_sensibilidad_etapa_final_v7'] = resultado['muestra_provisional_v7']

def actualizar(id_proceso, cambios):
    m = resultado.id_del_proceso.eq(id_proceso)
    assert m.sum() == 1
    for columna, valor in cambios.items():
        resultado.loc[m, columna] = valor

actualizar('CO1.REQ.3208831', {
    'validacion_pdf_v7':'Validado_lote_completo_y_habilitacion',
    'precio_base_doc_v7':10000000, 'precio_final_doc_v7':13000000,
    'unidad_doc_v7':'COP/lote', 'habilitados_doc_v7':1,
    'ofertas_recibidas_doc_v7':3,'ofertas_economicas_admitidas_doc_v7':1,'oferentes_etapa_final_doc_v7':1,
    'decision_doc_v7':'Separar_un_habilitado_sin_subasta',
    'fuentes_pdf_v7':'Estudios previos 2022 pp. 6, 10-12, 27; Resolución 409 del 30/08/2022 pp. 1-6; Contrato 48 de 2022 pp. 1-3, 6 y 9.',
    'hallazgo_pdf_v7':'Un lote de 35.383 elementos; precio mínimo 10 millones y adjudicación 13 millones; tres ofertas recibidas, una habilitada. No hubo subasta al alza: adjudicación al único habilitado. El comprador paga a la entidad y asume costos de chatarrización.',
    'pendiente_pdf_v7':'Pago efectivo y ejecución no verificados; no se requieren para medir precio de adjudicación.',
    'ratio_doc_pct_v7':130.0, 'muestra_provisional_v7':False,'muestra_sensibilidad_etapa_final_v7':False,
    'mecanismo_observado_doc_v7':'Adjudicacion a unico habilitado; subasta prevista no realizada.'})
actualizar('CO1.REQ.1587255', {
    'validacion_pdf_v7':'Validado_lote_completo_y_habilitacion_con_desistimiento',
    'habilitados_doc_v7':2,'ofertas_recibidas_doc_v7':2,'ofertas_economicas_admitidas_doc_v7':2,'oferentes_etapa_final_doc_v7':1,
    'decision_doc_v7':'Incluir_provisional_dos_habilitados_excluir_sensibilidad_final',
    'fuentes_pdf_v7':'Estudios previos pp. 2-4; contrato CO1.PCCNTR.2007401 pp. 1-2; pliego MC-043-2020 pp. 15-16; Resolución 1056 del 25/11/2020 pp. 1-3.',
    'hallazgo_pdf_v7':'Lote completo como cuerpo cierto. Dos ofertas recibidas y habilitadas; ambos sobres admitidos. Un oferente desistió durante el término de mejora, uno continuó. Precio adjudicado 2.510.000.',
    'pendiente_pdf_v7':'No se conocen los montos de las dos ofertas iniciales ni el pago efectivo.',
    'muestra_provisional_v7':True,'muestra_sensibilidad_etapa_final_v7':False,
    'mecanismo_observado_doc_v7':'Sobre cerrado con oportunidad de mejora y desistimiento de un oferente.'})
actualizar('CO1.REQ.3107393', {
    'validacion_pdf_v7':'Validado_precio_inicial_con_terminacion_unilateral_posterior',
    'habilitados_doc_v7':2,'ofertas_recibidas_doc_v7':3,'ofertas_economicas_admitidas_doc_v7':2,'oferentes_etapa_final_doc_v7':2,
    'decision_doc_v7':'Separar_adjudicacion_con_defecto_habilitacion_posterior',
    'fuentes_pdf_v7':'Estudio previo definitivo pp. 14-17 y 40; Resolución 048 de 2022 pp. 1-3; Acta 039-2022 pp. 3-6; Resolución 050 del 30/08/2022 pp. 1-5.',
    'hallazgo_pdf_v7':'Dos oferentes formalmente habilitados compitieron y mejoraron las ofertas. Adjudicación inicial 26.153.000 IVA incluido. Resolución 050 termina unilateralmente contrato 039 y ordena liquidación: adjudicatario contaba con una sede autorizada frente a cuatro exigidas. No acredita recaudo ni venta ejecutada.',
    'pendiente_pdf_v7':'Liquidación, pago efectivo y eventual nueva adjudicación no verificados.',
    'muestra_provisional_v7':False,'muestra_sensibilidad_etapa_final_v7':False,
    'estado_ejecucion_doc_v7':'Terminacion unilateral ordenada 2022-08-30; liquidacion ordenada',
    'mecanismo_observado_doc_v7':'Sobre cerrado con mejora unica; dos ofertas finales.',
    'alerta_elegibilidad_doc_v7':'Defecto de habilitacion del ganador constatado posteriormente por la entidad.'})
actualizar('CO1.REQ.3263056', {'ofertas_recibidas_doc_v7':3,'ofertas_economicas_admitidas_doc_v7':1,'oferentes_etapa_final_doc_v7':1,'mecanismo_observado_doc_v7':'Adjudicacion al unico habilitado.'})
# Recalcular solo razones respaldadas por precios documentados; no sustituir VRA original.
for id_proceso in ['CO1.REQ.1587255','CO1.REQ.3107393','CO1.REQ.3208831']:
    m = resultado.id_del_proceso.eq(id_proceso)
    resultado.loc[m,'ratio_doc_pct_v7'] = 100 * resultado.loc[m,'precio_final_doc_v7'] / resultado.loc[m,'precio_base_doc_v7']
assert resultado[base.columns].equals(base)
assert len(resultado) == 180 and resultado.id_del_proceso.is_unique
assert resultado.muestra_provisional_v7.sum() == 83
assert resultado.muestra_sensibilidad_etapa_final_v7.sum() == 82
salida = carpeta / 'M2_bitacora_integrada_v7.csv'
resultado.to_csv(salida, index=False, encoding='utf-8-sig')
print('Bitácora guardada:', salida)
for c in ['muestra_provisional_v7','muestra_sensibilidad_etapa_final_v7']:
    print(c, resultado[c].sum())
    print(pd.crosstab(resultado.loc[resultado[c],'grupo_economico'],resultado.loc[resultado[c],'modalidad_de_contratacion']))
