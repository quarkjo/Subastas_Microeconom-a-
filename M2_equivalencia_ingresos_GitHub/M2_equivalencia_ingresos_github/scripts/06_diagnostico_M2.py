# Reconstrucción portable del diagnóstico exploratorio del 7 de diciembre.
# %% Librerías y rutas
from pathlib import Path
import argparse

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
MOD = 'modalidad_de_contratacion'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--actual', action='store_true',
                        help='Usar los resultados de una nueva descarga del script 05.')
    args = parser.parse_args()
    destino = RAIZ / 'resultados' / ('consulta_actual' if args.actual else 'reproduccion_2026_12_07')
    destino.mkdir(parents=True, exist_ok=True)
    archivo = destino / 'M2_secop_limpio.csv'
    if not archivo.exists() and not args.actual:
        archivo = RAIZ / 'datos' / 'M2_secop_limpio.csv'
    df = pd.read_csv(archivo)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', 200)
    print('ESTADISTICAS GENERALES:')
    print(df.groupby(MOD).recaudo_relativo.describe().round(2).to_string())
    columnas = ['id_del_proceso', 'nombre_del_procedimiento', 'precio_base',
                'valor_total_adjudicacion', 'recaudo_relativo']
    for modalidad, grupo in df.groupby(MOD):
        print('\nMODALIDAD:', modalidad)
        print('\nCINCO VALORES MAS ALTOS:')
        print(grupo.nlargest(5, 'recaudo_relativo')[columnas].to_string(index=False))
        print('\nCINCO VALORES MAS BAJOS:')
        print(grupo.nsmallest(5, 'recaudo_relativo')[columnas].to_string(index=False))
    df['proveedores_unicos_con'] = pd.to_numeric(df.proveedores_unicos_con, errors='coerce')
    print('\nNUMERO DE PROVEEDORES:')
    print(df.groupby(MOD).proveedores_unicos_con.describe().round(2).to_string())
    fechas = pd.to_datetime(df.fecha_de_publicacion_del, errors='coerce', format='mixed')
    print('\nPERIODO DISPONIBLE:')
    print('Inicio:', fechas.min(), '\nFinal:', fechas.max())
    print('\nANALISIS DE SENSIBILIDAD (NO limpieza definitiva):')
    for inferior, superior in [(50, 500), (80, 300), (100, 200)]:
        muestra = df[df.recaudo_relativo.between(inferior, superior)]
        print(f'\nINTERVALO: {inferior}% - {superior}%')
        print(muestra.groupby(MOD).recaudo_relativo.agg(['count','mean','median','std']).round(2).to_string())
    print('\nCATEGORIAS COMUNES:')
    categorias = pd.crosstab(df.codigo_principal_de_categoria, df[MOD])
    categorias = categorias[(categorias > 0).all(axis=1)].copy()
    categorias['Total'] = categorias.sum(axis=1)
    print(categorias.sort_values('Total', ascending=False).to_string())
    revision = df[df.codigo_principal_de_categoria == 'V1.11191600'].copy()
    cols = ['id_del_proceso', 'nombre_del_procedimiento', MOD, 'entidad', 'precio_base',
            'valor_total_adjudicacion', 'recaudo_relativo', 'proveedores_unicos_con']
    revision[cols].sort_values('recaudo_relativo').to_csv(destino / 'M2_revision_chatarra.csv', index=False, encoding='utf-8-sig')
    print('\nArchivo de revision de chatarra creado:', len(revision))
    # Complemento para la ruta del grupo: periodo propuesto, todavía no definitivo.
    print('\nPERIODO PROPUESTO 2020–2026 (exploratorio):')
    periodo = df[fechas.between('2020-01-01', '2026-12-31 23:59:59')]
    print(periodo.groupby(MOD).size().to_string())
    print('\nProveedores registrados:')
    print(pd.crosstab(periodo[MOD], periodo.proveedores_unicos_con).to_string())


if __name__ == '__main__':
    main()
