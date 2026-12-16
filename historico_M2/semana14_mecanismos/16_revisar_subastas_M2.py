"""Incorpora evidencia documental de cuatro procedimientos. No altera datos originales.
Ejecutar desde la raiz del proyecto o indicar la carpeta de datos como argumento.
"""
from pathlib import Path
import sys
import pandas as pd


def actualizar(carpeta):
    carpeta = Path(carpeta)
    df = pd.read_csv(carpeta / 'M2_bitacora_integrada_v9.csv')
    assert len(df) == 180 and df.id_del_proceso.is_unique
    original = df.copy(deep=True)
    df['muestra_provisional_v10'] = df['muestra_provisional_v9'].copy()
    df['muestra_sensibilidad_etapa_final_v10'] = df['muestra_sensibilidad_etapa_final_v9'].copy()
    # Los valores NaN significan que el documento no permite establecer la variable.
    numericas = ['ofertas_recibidas', 'habilitados', 'autores_lances', 'precio_base_documental',
                 'precio_inicio_lances', 'precio_final_documental']
    textos = ['fuente', 'unidad', 'hallazgo', 'pendiente', 'decision', 'estado_validacion']
    for c in numericas:
        df[c+'_v10'] = float('nan')
    for c in textos:
        df[c+'_v10'] = pd.Series(pd.NA,index=df.index,dtype='string')
    registros = {
        'CO1.REQ.6607388': dict(ofertas_recibidas=3, habilitados=3, autores_lances=3,
            precio_base_documental=45360000, precio_final_documental=72100000,
            fuente='Acta 031 de 03/10/2024, pp. 2-4, 6-9; Resolución 054 de 03/10/2024, pp. 1-2 impresas',
            unidad='Lote de 48 vehículos; ambos precios con IVA',
            hallazgo='Subasta electrónica con lances crecientes y tres oferentes. El acta la denomina inversa; CCE no identificó fallas tras reclamación. Adjudicación confirmada.',
            pendiente='No se verifica pago efectivo; el estado contractual es Modificado, no se usa valor posterior.',
            decision='Conservar', estado_validacion='Precios y competencia inicial confirmados'),
        'CO1.REQ.3056302': dict(ofertas_recibidas=4, habilitados=2, autores_lances=2,
            precio_base_documental=1767000, precio_final_documental=2095277.5,
            fuente='Resolución DTV 083 de 19/07/2022, pp. 1-5',
            unidad='Conjunto de 357 bienes; presupuesto estimado y adjudicación',
            hallazgo='Dos habilitados realizaron lances; uno no válido causó su salida. Subasta suspendida y reanudada. Diferencia de $0.50 respecto a SECOP.',
            pendiente='Confirmar precio mínimo y tratamiento tributario en pliego; no consta pago efectivo.',
            decision='Conservar provisionalmente; separar en sensibilidad de etapa final', estado_validacion='Montos y habilitación confirmados; base estimada e impuestos pendientes'),
        'CO1.REQ.5314038': dict(ofertas_recibidas=4, habilitados=2, autores_lances=1,
            precio_final_documental=2400000,
            fuente='Resolución 426 de 07/12/2023, pp. 1-3',
            unidad='Bienes muebles para chatarrizar y material reciclable; cantidad no especificada',
            hallazgo='Dos habilitados; dos lances del mismo oferente. Resolución dice subasta electrónica y sobre cerrado; referencia 009 de 2023 difiere de subasta 01 en base, pero entidad, objeto, monto y número de ofertas coinciden.',
            pendiente='Confirmar identidad con pliego/acta, precio mínimo $2345100, unidades e impuestos. No inferir competencia por lances de un solo autor.',
            decision='Conservar provisionalmente; separar en sensibilidad de etapa final', estado_validacion='Adjudicación e indicios de habilitación; identidad y precio base pendientes'),
        'CO1.REQ.5094760': dict(ofertas_recibidas=5, habilitados=3, autores_lances=2,
            precio_base_documental=199583420, precio_inicio_lances=203973740, precio_final_documental=276000000,
            fuente='Resolución 262 INV-SA-0012-2023, pp. 1-3',
            unidad='Una unidad de venta de inservibles en registro de lances; presupuesto y adjudicación con IVA',
            hallazgo='Tres habilitados, 16 lances de dos oferentes; mayor lance $277M inválido según resolución, adjudicación $276M. Valor inicial de tabla difiere del presupuesto. Fecha de firma impresa 07/06/2023 anterior a cronología de octubre.',
            pendiente='Determinar precio mínimo aplicable con pliego/adenda/acta y aclarar fecha; no corregir automáticamente.',
            decision='Separar provisionalmente por discrepancia de denominador', estado_validacion='Competencia y adjudicación confirmadas; denominador ambiguo'),
    }
    for pid, valores in registros.items():
        m = df.id_del_proceso.eq(pid)
        assert m.sum() == 1 and df.loc[m,'muestra_provisional_v9'].iloc[0]
        for c,v in valores.items():
            df.loc[m,c+'_v10'] = v
    df.loc[df.id_del_proceso.eq('CO1.REQ.5094760'),'muestra_provisional_v10'] = False
    df.loc[df.id_del_proceso.isin(['CO1.REQ.5094760','CO1.REQ.3056302','CO1.REQ.5314038']), 'muestra_sensibilidad_etapa_final_v10'] = False
    df['vra_base_documental_indicativo_v10'] = 100*df.precio_final_documental_v10/df.precio_base_documental_v10
    df['vra_inicio_lances_indicativo_v10'] = 100*df.precio_final_documental_v10/df.precio_inicio_lances_v10
    pd.testing.assert_frame_equal(df[original.columns], original)
    df.to_csv(carpeta/'M2_bitacora_integrada_v10.csv',index=False,encoding='utf-8-sig')
    print(df.groupby(['grupo_economico','modalidad_de_contratacion']).muestra_provisional_v10.sum())
    print('Muestra provisional:',df.muestra_provisional_v10.sum())
    print('Sensibilidad etapa final:',df.muestra_sensibilidad_etapa_final_v10.sum())

if __name__ == '__main__':
    actualizar(sys.argv[1] if len(sys.argv)>1 else 'datos')
