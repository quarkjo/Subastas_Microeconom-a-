"""M2: selección provisional y auditoría de comparabilidad (sin cambiar el VRA).
Ejecutar desde la raíz del proyecto: python semana14_mecanismos/09_depurar_M2.py
También admite --datos RUTA para usar otra carpeta.
"""
import argparse
from pathlib import Path
import unicodedata
import pandas as pd


def normalizar(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', str(texto).lower())
                   if unicodedata.category(c) != 'Mn')


def depurar(carpeta):
    df = pd.read_csv(carpeta / 'M2_muestra_integrada.csv')
    contratos = pd.read_csv(carpeta / 'M2_contratos_electronicos.csv')
    bitacora = pd.read_csv(carpeta / 'M2_bitacora_revision_documental_v3.csv')
    assert df['id_del_proceso'].is_unique
    assert df['id_del_portafolio'].is_unique
    assert contratos['id_contrato'].is_unique
    assert bitacora['id_del_proceso'].is_unique
    assert set(bitacora.id_del_proceso) == set(df.loc[df.revision_ampliada, 'id_del_proceso'])
    assert set(df.id_del_portafolio) == set(contratos.proceso_de_compra)
    assert contratos.valor_del_contrato.notna().all() and contratos.valor_del_contrato.gt(0).all()

    # Validar sumas desde la fuente contractual, no desde la columna ya agregada.
    resumen = contratos.groupby('proceso_de_compra').agg(
        suma_recalculada=('valor_del_contrato', 'sum'),
        conteo_recalculado=('id_contrato', 'size'),
        objetos_contractuales=('objeto_del_contrato', lambda s: ' | '.join(dict.fromkeys(s.dropna().astype(str))))
    )
    df = df.merge(resumen, left_on='id_del_portafolio', right_index=True,
                  how='left', validate='one_to_one')
    assert (df.suma_recalculada - df.valor_contractual_agregado).abs().lt(0.001).all()
    assert df.conteo_recalculado.eq(df.numero_contratos).all()
    df = df.merge(bitacora.drop(columns=[c for c in bitacora.columns if c in df.columns and c != 'id_del_proceso']),
                  on='id_del_proceso', how='left', validate='one_to_one')

    # Criterios de cribado, no certificación documental. No se altera el VRA.
    df['diferencia_abs_cop'] = (df.suma_recalculada - df.valor_total_adjudicacion).abs()
    df['alerta_diferencia_monetaria'] = df.diferencia_abs_cop.ge(1)
    estados_revisar = ['enviado proveedor', 'en aprobacion', 'suspendido']
    df['alerta_estado_contractual'] = df.estado_contrato_individual.map(normalizar).isin(estados_revisar)
    df['alerta_contratos_multiples'] = df.numero_contratos.gt(1)
    df['alerta_objeto_contractual'] = df.objetos_contractuales.map(normalizar).str.contains(
        r'chatarr|\bkilos?\b|\bkilogramos?\b|\bpor peso\b|destrucci|desintegra|desnaturaliz|recicl|ferroso|residu|disposicion final|destinacion final|\bsubgrupos?\b|\blotes\b',
        regex=True, na=False)
    df['muestra_provisional'] = ~(df.revision_ampliada | df.alerta_diferencia_monetaria |
                                 df.alerta_estado_contractual | df.alerta_contratos_multiples)
    df['muestra_igualdad_exacta'] = df.muestra_provisional & df.diferencia_abs_cop.eq(0)
    df['muestra_estricta_texto'] = df.muestra_provisional & ~df.alerta_objeto_contractual
    motivos = {'revision_ampliada':'Alerta previa de VRA, título o lotes',
               'alerta_diferencia_monetaria':'Diferencia monetaria de al menos 1 COP',
               'alerta_estado_contractual':'Estado contractual por revisar',
               'alerta_contratos_multiples':'Múltiples contratos',
               'alerta_objeto_contractual':'Texto contractual con indicios de unidades, disposición o lotes'}
    df['motivos_revision_actual'] = df.apply(lambda r: ' | '.join(v for k,v in motivos.items() if r[k]), axis=1)
    df['decision_actual'] = 'Separar provisionalmente; revisión pendiente'
    df.loc[df.muestra_provisional, 'decision_actual'] = 'Incluir provisionalmente; comparabilidad no certificada'
    df.loc[df.muestra_provisional & df.alerta_objeto_contractual, 'decision_actual'] = 'Incluir solo en muestra provisional amplia; revisar texto contractual'
    df['vra_original_conservado'] = df.recaudo_relativo
    df['diferencia_con_total_documental'] = df.suma_recalculada - df.valor_agregado_oficial
    df.to_csv(carpeta / 'M2_bitacora_integrada_v4.csv', index=False, encoding='utf-8-sig')
    df[df.muestra_provisional].to_csv(carpeta / 'M2_muestra_provisional_85.csv', index=False, encoding='utf-8-sig')
    df[df.muestra_estricta_texto].to_csv(carpeta / 'M2_muestra_estricta_texto.csv', index=False, encoding='utf-8-sig')
    print('Procedimientos:', len(df))
    print('Muestra provisional:', df.muestra_provisional.sum())
    print('Igualdad exacta:', df.muestra_igualdad_exacta.sum())
    print('Muestra estricta por texto:', df.muestra_estricta_texto.sum())
    print(pd.crosstab(df.modalidad_de_contratacion, df.muestra_provisional))
    return df


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--datos', type=Path, default=Path(__file__).resolve().parent.parent / 'datos')
    args = parser.parse_args()
    depurar(args.datos)
