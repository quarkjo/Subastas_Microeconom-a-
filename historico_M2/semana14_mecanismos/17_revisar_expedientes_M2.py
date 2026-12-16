# %% Actualizacion documental v11: ocho procedimientos, 14 PDF.
# Ejecutar desde la raiz del proyecto o junto al CSV v10.
from pathlib import Path
import pandas as pd

# %% Cargar y conservar la version anterior
carpeta = Path('datos') if Path('datos/M2_bitacora_integrada_v10.csv').is_file() else Path('.')
base = pd.read_csv(carpeta / 'M2_bitacora_integrada_v10.csv')
assert len(base) == 180 and base.id_del_proceso.is_unique
original = base.copy(deep=True)

# %% Evidencia transcrita de los documentos, no inferida del VRA.
# n_final: autores de mejoras/lances documentados; no equivale al numero de ofertas iniciales vigentes.
# base_doc y final_doc: valores de referencia documentados, con alcance en unidad y nota.
# comparable: comparabilidad monetaria documental suficiente para VRA de adjudicacion total.
# incluir: conservar en muestra provisional, no certifica toda la observacion.
registros = [
 dict(id='CO1.REQ.3048351',recibidas=3,habilitados=3,n_final=3,base_doc=29020554,final_doc=191000000,inicio=None,unidad='Lote de vehiculos; precio total',mecanismo='Sobre cerrado con una mejora',comparable=True,incluir=True,sensibilidad=True,estado='Precios y competencia documentados',fuente='ACTA DE ADJUDICACION PROC079-CHATARRIZACION.pdf p.3; resol 000498 del 15jul2022.pdf pp.1-3',nota='Tres ofertas iniciales: 130000000, 36000000, 30747276; finales: 191000000, 190000000, 185000000. Precio minimo incluye impuestos y retenciones; adjudicacion incluye IVA y demas cargos.',pendiente='No se verifica pago o ejecucion; se analiza adjudicacion.'),
 dict(id='CO1.REQ.2312001',recibidas=3,habilitados=3,n_final=1,base_doc=570000,final_doc=2800000,inicio=2700000,unidad='Venta de equipos y mobiliario obsoleto; total sin IVA',mecanismo='Sobre cerrado con una mejora',comparable=True,incluir=True,sensibilidad=False,estado='Precios y competencia inicial documentados',fuente='RESOLUCION 059 2021.pdf pp.1-3; 6. ACTA NUMERO 035.pdf pp.1-3; documentos audiencia_0001.pdf pp.1,5',nota='Tres ofertas iniciales admitidas (2700000, 570000, 1000000). Solo un apoderado de oferente asistio y mejoro a 2800000; las otras ofertas permanecieron en el cuadro final. Ambos montos excluyen IVA.',pendiente='Separar en sensibilidad de participacion activa final; no confundir ausencia de mejora con rechazo.'),
 dict(id='CO1.REQ.2134556',recibidas=2,habilitados=1,n_final=None,base_doc=None,final_doc=None,inicio=None,unidad='Bienes muebles para desintegracion',mecanismo='Seleccion por puntaje (precio 300 de 500)',comparable=False,incluir=False,sensibilidad=False,estado='Un habilitado en evaluacion; mecanismo no puramente precio',fuente='EVALUACION SAMC-SDI-1800-941 ENAJENACION DE BIENES MUEBLES.pdf pp.2,4,5,10',nota='Un rechazo por garantia insubsanable; otro habilitado. Criterios tecnicos y apoyo industria tambien ponderados.',pendiente='Resolucion final no aportada; precios originales no validados en este PDF.'),
 dict(id='CO1.REQ.3658602',recibidas=2,habilitados=1,n_final=None,base_doc=756000,final_doc=756000,inicio=None,unidad='Lote equipos y mobiliario',mecanismo='Sobre cerrado; unico habilitado',comparable=False,incluir=False,sensibilidad=False,estado='Un habilitado documentado',fuente='acta adjudicacion chatarra(1)-1(1)-1.pdf pp.1-3,29-31',nota='Acta 047: un unico habilitado definitivo; adjudicacion nominal igual a minimo, final incluye IVA. SECOP tambien clasifica sobre cerrado (no subasta ascendente).',pendiente='Confirmar tratamiento IVA del minimo si se usa ratio fuera de muestra.'),
 dict(id='CO1.REQ.4019380',recibidas=2,habilitados=1,n_final=0,base_doc=54650000,final_doc=54730000,inicio=None,unidad='Total de dos items; IVA incluido',mecanismo='Subasta prevista no realizada',comparable=True,incluir=False,sensibilidad=False,estado='Precios documentados; un habilitado economico',fuente='RESOLUCION ADJUDICACIÓN.pdf pp.1,3-5,7',nota='Dos habilitados tecnicamente; uno rechazado en evaluacion economica. No hubo subasta. Precio base y adjudicacion incluyen IVA.',pendiente='No se analiza como subasta competitiva.'),
 dict(id='CO1.REQ.7169928',recibidas=3,habilitados=2,n_final=2,base_doc=5287162,final_doc=24790491.30,inicio=5459970,unidad='Total de adjudicacion; base estimada SECOP',mecanismo='Subasta ascendente efectuada',comparable=False,incluir=True,sensibilidad=True,estado='Competencia y adjudicacion documentadas; reserva pendiente',fuente='RESOLUCIÓN DE ADJUDICACIÓN SAEBS-042-BAS22-2024 FDO.pdf pp.2-6; INFORME DE SUBASTA DE ENAJENACIÓN 2024.pdf pp.1-2; INFORME DE SELECCIÓN SAEBS-042-BAS22-2024 FDO.pdf p.1',nota='Dos ofertas iniciales admitidas 5287162 y 5459970; 58 lances (28 y 30). El valor inicial de la subasta es la mayor oferta inicial, no necesariamente el precio minimo. Encabezados internos de resolucion tienen otra fecha y numero; informe de seleccion confirma adjudicacion de diciembre.',pendiente='Pliego definitivo: confirmar reserva, cantidades y tratamiento tributario. No sustituir base por oferta inicial mas alta.'),
 dict(id='CO1.REQ.8459534',recibidas=None,habilitados=2,n_final=None,base_doc=None,final_doc=27456,inicio=None,unidad='Valor unitario estimado; venta por lotes',mecanismo='Subasta electronica por lotes',comparable=False,incluir=False,sensibilidad=False,estado='Competencia confirmada; monto unitario',fuente='RESOLUCION 212-2025 ADJUDICACION INV-SA-0111-2025 VENTA INSERVIBLES.PDF pp.1-2',nota='Dos habilitados y participantes; adjudicacion de 27456 como valor unitario estimado, no ingreso total. Base original 20814 no documentada aqui.',pendiente='Precios y cantidades por lote/material para reconstruir total comparable.'),
 dict(id='CO1.REQ.8764411',recibidas=2,habilitados=1,n_final=0,base_doc=717,final_doc=740,inicio=None,unidad='COP/kg; valor total indeterminado',mecanismo='Subasta prevista no realizada',comparable=False,incluir=False,sensibilidad=False,estado='Un habilitado; avalúo no es precio de venta',fuente='14. Resolucion de adjudicacion.pdf pp.1,3-5; Recomedacion comite evaluador.pdf pp.1-2',nota='Avalúo 134205200 utilizado para garantias; precio unitario estimado 717 y oferta 740. SECOP registra avalúo tanto en base como adjudicacion. Ratio unitario no mide ingreso total.',pendiente='Cantidad efectiva vendida desconocida; no procede VRA total.')]

# %% Aplicar decisiones sin alterar columnas originales
base['muestra_provisional_v11'] = base['muestra_provisional_v10'].copy()
base['muestra_sensibilidad_etapa_final_v11'] = base['muestra_sensibilidad_etapa_final_v10'].copy()
campos = ['recibidas','habilitados','n_final','base_doc','final_doc','inicio','unidad','mecanismo','comparable','estado','fuente','nota','pendiente']
for campo in campos:
    base[campo+'_v11'] = pd.Series([None]*len(base), dtype=object)
base['vra_documental_comparable_v11'] = float('nan')
base['ratio_referencia_indicativo_v11'] = float('nan')
base['ratio_inicio_lances_v11'] = float('nan')
for r in registros:
    m = base.id_del_proceso.eq(r['id'])
    assert m.sum() == 1, r['id']
    for campo in campos:
        base.loc[m,campo+'_v11'] = r[campo]
    base.loc[m,'muestra_provisional_v11'] = r['incluir']
    base.loc[m,'muestra_sensibilidad_etapa_final_v11'] = r['sensibilidad']
    if r['base_doc'] and r['final_doc'] is not None:
        ratio = 100*r['final_doc']/r['base_doc']
        base.loc[m,'ratio_referencia_indicativo_v11'] = ratio
        if r['comparable']:
            base.loc[m,'vra_documental_comparable_v11'] = ratio
    if r['inicio'] and r['final_doc'] is not None:
        base.loc[m,'ratio_inicio_lances_v11'] = 100*r['final_doc']/r['inicio']

# %% Validar y guardar
pd.testing.assert_frame_equal(base[original.columns],original)
assert not (base.muestra_sensibilidad_etapa_final_v11 & ~base.muestra_provisional_v11).any()
base.to_csv(carpeta/'M2_bitacora_integrada_v11.csv',index=False,encoding='utf-8-sig')
muestra=base[base.muestra_provisional_v11].copy()
print('Muestra anterior:', int(base.muestra_provisional_v10.sum()))
print('Muestra provisional v11:', len(muestra))
print('Sensibilidad etapa final:',int(base.muestra_sensibilidad_etapa_final_v11.sum()))
print(pd.crosstab(muestra.grupo_economico,muestra.modalidad_de_contratacion,margins=True))
print('Registros de la bitacora:',len(base))
