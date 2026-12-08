# Reconstrucción portable del trabajo del 7 de diciembre de 2026.
# Por defecto trabaja con la descarga original, sin Internet.
# %% Librerías y rutas
from pathlib import Path
import argparse

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / 'datos'
RESULTADOS = RAIZ / 'resultados'
URL = 'https://www.datos.gov.co/resource/p6dx-8zbt.json'
CAMPOS = ['id_del_proceso', 'nombre_del_procedimiento', 'modalidad_de_contratacion',
          'codigo_principal_de_categoria', 'estado_resumen', 'entidad',
          'departamento_entidad', 'fecha_de_publicacion_del', 'precio_base',
          'valor_total_adjudicacion', 'proveedores_unicos_con']
MOD = 'modalidad_de_contratacion'


def descargar():
    # Paginación: no se presume que el conjunto siga teniendo 1430 filas.
    filas, offset, limite = [], 0, 5000
    while True:
        parametros = {'$select': ','.join(CAMPOS),
                      '$where': "upper(modalidad_de_contratacion) like '%ENAJEN%'",
                      '$order': 'id_del_proceso', '$limit': limite, '$offset': offset}
        r = requests.get(URL, params=parametros, timeout=120)
        r.raise_for_status()
        pagina = r.json()
        filas.extend(pagina)
        if len(pagina) < limite:
            break
        offset += limite
    return pd.DataFrame(filas, columns=CAMPOS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--descargar', action='store_true',
                        help='Consulta actual a SECOP II sin sobrescribir la copia histórica.')
    args = parser.parse_args()
    RESULTADOS.mkdir(exist_ok=True)
    destino = RESULTADOS / ('consulta_actual' if args.descargar else 'reproduccion_2026_12_07')
    destino.mkdir(exist_ok=True)
    df = descargar() if args.descargar else pd.read_csv(DATOS / 'M2_secop_original.csv')
    if args.descargar:
        df.to_csv(destino / 'M2_secop_original.csv', index=False, encoding='utf-8-sig')
    print('RESULTADOS:')
    print(df.groupby(MOD).size().to_string())
    for col in ['precio_base', 'valor_total_adjudicacion']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    positivos = df[(df.precio_base > 0) & (df.valor_total_adjudicacion > 0)]
    print('\nPROCESOS CON PRECIOS POSITIVOS:')
    print(positivos.groupby(MOD).size().to_string())
    print('\nCATEGORIAS Y ESTADOS (30 combinaciones principales):')
    print(positivos.groupby([MOD, 'codigo_principal_de_categoria', 'estado_resumen'])
          .size().sort_values(ascending=False).head(30).to_string())
    limpia = positivos[positivos.estado_resumen == 'Adjudicado'].copy()
    limpia['recaudo_relativo'] = 100 * limpia.valor_total_adjudicacion / limpia.precio_base
    limpia.to_csv(destino / 'M2_secop_limpio.csv', index=False, encoding='utf-8-sig')
    print('\nBASE DESCARGADA:', len(df))
    print('PROCESOS ADJUDICADOS CON PRECIOS POSITIVOS:', len(limpia))
    print('IDs de proceso repetidos:', limpia.id_del_proceso.duplicated().sum())
    print('\nESTADISTICAS PRELIMINARES:')
    print(limpia.groupby(MOD).recaudo_relativo.describe().round(2).to_string())
    print('\nRESULTADOS PARA CHATARRA:')
    print(limpia[limpia.codigo_principal_de_categoria == 'V1.11191600']
          .groupby(MOD).recaudo_relativo.describe().round(2).to_string())
    print('\nSalida:', destino)


if __name__ == '__main__':
    main()
