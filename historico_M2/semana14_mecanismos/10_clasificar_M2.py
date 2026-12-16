# %% 1. Importar bibliotecas y cargar base
from pathlib import Path
import re
import unicodedata
import pandas as pd

# Funciona desde la raiz del proyecto o desde la carpeta del script.
raiz = Path(__file__).resolve().parent
carpeta = raiz if (raiz / 'M2_bitacora_integrada_v4.csv').exists() else raiz.parent / 'datos'
df = pd.read_csv(carpeta / 'M2_bitacora_integrada_v4.csv')

# %% 2. Definir criterios sin utilizar precios ni VRA
# Los grupos son proxies economicos, no tipos de valoraciones observadas.
def normalizar(texto):
    texto = unicodedata.normalize('NFKD', str(texto).lower())
    texto = ''.join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r'\s+', ' ', texto)

comercial = r'\baguardiente\b'
recuperacion = r'chatarr\w*|recicl\w*|material ferroso|materiales? metalicos?|desintegr\w*|desnaturaliz\w*|destrucci\w*|\braee\w*|clasificacion de residuos|material recuperable'
ambigua = r'\bo venta publica\b|\bo venta de bienes\b'
uso = r'\bvehicul\w*|\bautomotor\w*|\bautomovil\w*|\bcamion\w*|\bambulancia\w*|\bmaquinaria\b|\bretroexcavadora\b|\bvolqueta\b|\btractor\b|\bbuldozer\b|\bmotocicleta\w*|\binmueble\w*|\bterreno\w*|\bpredio\w*|\bparqueadero\w*|\bequipos ferreos\b|\bembarcacion\w*|\baeronave\w*|\brenault\b|\bcontenedor\w*'
deterioro = r'inservibl\w*|inutiliz\w*|obsolet\w*|deteriorad\w*|improductiv\w*|en abandono|vida util|disposicion final|destinacion final|fuera de servicio|fuselaje'


def clasificar(fila):
    titulo = normalizar(fila['nombre_del_procedimiento'])
    objeto = normalizar(fila['objetos_contractuales'])
    texto = titulo + ' | ' + objeto
    # La finalidad de aprovechamiento prima sobre el tipo fisico (ej. vehiculo para chatarra).
    m = re.search(comercial, texto)
    if m:
        return ('Reventa o aprovechamiento', 'Comercializacion', m.group())
    m = re.search(recuperacion, texto)
    if m:
        # Una lista de destinos alternativos no establece cual se aplica.
        a = re.search(ambigua, texto)
        if a:
            return ('Indeterminado', 'Destino alternativo', a.group())
        return ('Reventa o aprovechamiento', 'Recuperacion de materiales', m.group())
    m = re.search(uso, texto)
    if m:
        if re.search(r'\bbajas y camioneta\b', titulo):
            return ('Indeterminado', 'Lote mixto no especificado', 'bajas y camioneta')
        a = re.search(deterioro, texto)
        if a:
            return ('Indeterminado', 'Activo con destino incierto', m.group() + '; ' + a.group())
        return ('Uso directo potencial', 'Activo durable o productivo', m.group())
    return ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica')

# %% 3. Aplicar las reglas a los 180 procedimientos
cols = ['grupo_economico', 'subgrupo_economico', 'evidencia_clasificacion']
df[cols] = df.apply(clasificar, axis=1, result_type='expand')
assert len(df) == 180 and df['id_del_proceso'].is_unique

# %% 4. Comprobar soporte por modalidad (sin calcular resultados monetarios)
for nombre, muestra in [('Completa', df), ('Provisional', df[df['muestra_provisional']]), ('Restrictiva', df[df['muestra_estricta_texto']])]:
    print('\n' + nombre)
    print(pd.crosstab(muestra['grupo_economico'], muestra['modalidad_de_contratacion'], margins=True).to_string())

# %% 5. Guardar base y registro auditable
for nombre, muestra in [('clasificada_180', df), ('clasificada_85', df[df['muestra_provisional']]), ('clasificada_64', df[df['muestra_estricta_texto']])]:
    muestra.to_csv(carpeta / f'M2_muestra_{nombre}.csv', index=False, encoding='utf-8-sig')

columnas = ['id_del_proceso', 'nombre_del_procedimiento', 'objetos_contractuales', 'grupo_economico', 'subgrupo_economico', 'evidencia_clasificacion', 'muestra_provisional', 'muestra_estricta_texto']
df[columnas].to_csv(carpeta / 'M2_clasificacion_auditoria.csv', index=False, encoding='utf-8-sig')
