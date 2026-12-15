"""M2: registrar revisión manual de siete PDF (cinco expedientes).
Ejecutar desde la raíz del proyecto. Conserva todas las columnas de v8.
Los precios se transcriben de documentos oficiales; no son pagos recibidos.
"""
from pathlib import Path
import pandas as pd


def actualizar(carpeta):
    carpeta = Path(carpeta)
    original = pd.read_csv(carpeta / 'M2_bitacora_integrada_v8.csv')
    assert len(original) == 180 and original.id_del_proceso.is_unique
    df = original.copy()
    # Los estados de habilitación son los de las evaluaciones definitivas,
    # excepto Amagá, donde sólo conocemos los admitidos en la ficha pública.
    registros = [
        dict(id='CO1.REQ.4679188', recibidas=5, habilitados=None, admitidos_ficha=3,
             base_doc=None, base_ficha=21102999, final=62000000, base_sin_iva=None, final_sin_iva=None,
             unidad='Conjunto de vehículos y motocicletas; ficha: 1 UN',
             fuente='RESOLUCION DE ADJUDICACION (1).pdf, resolución 1728 de 27/06/2023, pp. 1-2; ficha SECOP MCEA-002-2023 pp. 1-3',
             hallazgo='Cinco propuestas; ficha con tres admitidos y dos rechazados. Resolución confirma precio final y retiro de todos los vehículos, no número exacto de sobres económicos válidos ni precio mínimo.',
             pendiente='Estudios previos: mínimo y alcance; acta de apertura económica o informe definitivo: habilitados y ofertas válidas.', incluir=True),
        dict(id='CO1.REQ.2139832', recibidas=4, habilitados=1, admitidos_ficha=None,
             base_doc=15978463.20, base_ficha=15978463.20, final=17535060, base_sin_iva=36798*360+300*600, final_sin_iva=None,
             unidad='36.798 kg de vehículos y 300 kg de repuestos; cantidades de referencia',
             fuente='RESOLUCION 251 ADJUDICACION.pdf, resolución 251 de 30/07/2021, pp. 1-2, 6-7, 10-11',
             hallazgo='Único habilitado en evaluación definitiva. Precio mínimo y adjudicación incluyen IVA según cuadro de precios; cantidades comparables.',
             pendiente='Ninguno para excluir por competencia final; pagos y ejecución no verificados.', incluir=False),
        dict(id='CO1.REQ.7050614', recibidas=4, habilitados=1, admitidos_ficha=None,
             base_doc=16871225, base_ficha=16871225, final=19848500, base_sin_iva=28355*500, final_sin_iva=None,
             unidad='27.335 kg de vehículos y 1.020 kg de repuestos; cantidades de referencia',
             fuente='RESOLUCION 467 ADJUDICACION.pdf, resolución 467 de 18/11/2024, pp. 1-4, 11; ACTA 745 AUDIENCIA.pdf pp. 2-4',
             hallazgo='Tres rechazados por requisito técnico. Único habilitado no mejoró oferta. Base 595 COP/kg y final 700 COP/kg incluyen IVA. Acta p. 4 menciona resolución 466, pero resolución aportada 467 y valores/objeto coinciden.',
             pendiente='Ninguno para excluir por competencia final; pagos y ejecución no verificados.', incluir=False),
        dict(id='CO1.REQ.5398927', recibidas=2, habilitados=1, admitidos_ficha=None,
             base_doc=13012055, base_ficha=13012055, final=14387500, base_sin_iva=28775*380, final_sin_iva=14387500,
             unidad='27.875 kg de vehículos y 900 kg de repuestos; cantidades de referencia',
             fuente='RESOLUCION 465 DECIDE PROCESO.pdf, resolución 465 de 27/12/2023, pp. 1-5, 9; ACTA 904 AUDIENCIA.pdf pp. 2-3',
             hallazgo='Único habilitado no mejoró oferta. Base publicada 452,20 COP/kg con IVA (380 sin IVA); adjudicación 500 COP/kg sin IVA según cuadro final y nota tributaria. Razón sin IVA es indicativa y no sustituye dato original.',
             pendiente='Ninguno para excluir por competencia final; homologación tributaria necesaria si se compara este grupo.', incluir=False),
        dict(id='CO1.REQ.1590906', recibidas=2, habilitados=1, admitidos_ficha=None,
             base_doc=None, base_ficha=5187638, final=7500000, base_sin_iva=None, final_sin_iva=6302520.99,
             unidad='Dos lotes: vehículos y repuestos; adjudicación total con IVA',
             fuente='15. RESOLUCION DE ADJUDICACION.pdf, resolución 340 de 26/11/2020, pp. 1-3; ficha SECOP 227COGFM 2020 p. 1',
             hallazgo='Un habilitado; oferta máxima inicial 6.723.500 COP mejorada a 7.500.000 COP. La resolución también llama mínimo a 6.723.500, en conflicto con ficha 5.187.638. No se corrige denominador sin pliego.',
             pendiente='Verificar mínimo original y su tratamiento tributario en pliego definitivo si se estudia grupo no competitivo.', incluir=False),
    ]
    columnas = {'recibidas':'ofertas_recibidas_doc_v9','habilitados':'habilitados_doc_v9','admitidos_ficha':'admitidos_ficha_v9','base_doc':'precio_minimo_confirmado_doc_v9','base_ficha':'precio_base_publicado_v9','final':'precio_final_doc_v9','base_sin_iva':'base_sin_iva_doc_v9','final_sin_iva':'final_sin_iva_doc_v9','unidad':'unidad_doc_v9','fuente':'fuentes_doc_v9','hallazgo':'hallazgo_doc_v9','pendiente':'pendiente_doc_v9'}
    for col in columnas.values():
        df[col] = None
    df['muestra_provisional_v9'] = df['muestra_provisional_v8'].copy()
    df['muestra_sensibilidad_etapa_final_v9'] = df['muestra_sensibilidad_etapa_final_v8'].copy()
    df['decision_doc_v9'] = None
    for r in registros:
        mask = df.id_del_proceso.eq(r['id'])
        assert mask.sum() == 1, r['id']
        for k,col in columnas.items():
            df.loc[mask,col] = r[k]
        df.loc[mask,'muestra_provisional_v9'] = r['incluir']
        if not r['incluir']:
            df.loc[mask,'muestra_sensibilidad_etapa_final_v9'] = False
        df.loc[mask,'decision_doc_v9'] = 'Conservar provisionalmente: competencia final pendiente' if r['incluir'] else 'Separar: un solo habilitado confirmado'
    for a,b,c in [('precio_final_doc_v9','precio_base_publicado_v9','vra_publicado_indicativo_v9'),('precio_final_doc_v9','precio_minimo_confirmado_doc_v9','vra_minimo_doc_v9'),('final_sin_iva_doc_v9','base_sin_iva_doc_v9','vra_sin_iva_indicativo_v9')]:
        df[c] = 100*pd.to_numeric(df[a],errors='coerce')/pd.to_numeric(df[b],errors='coerce')
    pd.testing.assert_frame_equal(df[original.columns],original)
    assert int(df.muestra_provisional_v9.sum()) == 84
    df.to_csv(carpeta/'M2_bitacora_integrada_v9.csv',index=False,encoding='utf-8-sig')
    print(df.groupby(['grupo_economico','modalidad_de_contratacion']).muestra_provisional_v9.sum())
    print('Muestra provisional:',df.muestra_provisional_v9.sum())
    return df

if __name__ == '__main__':
    actualizar('datos' if Path('datos/M2_bitacora_integrada_v8.csv').exists() else Path(__file__).resolve().parent)
