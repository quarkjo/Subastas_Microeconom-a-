# Datos y trazabilidad

Fuente: SECOP II – Procesos de Contratación, https://www.datos.gov.co/d/p6dx-8zbt. API: https://www.datos.gov.co/resource/p6dx-8zbt.json. Descarga: 7 de diciembre de 2026. Filtro de extracción: `upper(modalidad_de_contratacion) like '%ENAJEN%'`. Las modalidades observadas son enajenación con subasta y con sobre cerrado.

| Archivo | Filas | Descripción |
|---|---:|---|
| `M2_secop_original.csv` | 1430 | Copia histórica de la consulta |
| `M2_secop_limpio.csv` | 350 | Adjudicado y precios mayores que cero; añade cociente |
| `M2_revision_chatarra.csv` | 61 | Subconjunto V1.11191600 con columnas para revisión |

## Variables

| Campo | Uso en el proyecto |
|---|---|
| `id_del_proceso` | Identificador SECOP II |
| `nombre_del_procedimiento` | Descripción para revisión del objeto |
| `modalidad_de_contratacion` | Mecanismo de enajenación |
| `codigo_principal_de_categoria` | Clasificación UNSPSC registrada |
| `estado_resumen` | Estado publicado; no identifica por sí solo todos los desiertos |
| `entidad` | Entidad pública |
| `departamento_entidad` | Departamento de la entidad, no necesariamente ubicación del bien |
| `fecha_de_publicacion_del` | Fecha de publicación, no fecha efectiva de venta |
| `precio_base` | Precio base registrado; unidad pendiente de validar |
| `valor_total_adjudicacion` | Valor registrado; unidad y naturaleza pendientes de validar |
| `proveedores_unicos_con` | Proveedores registrados con respuestas; aproximación a competencia |
| `recaudo_relativo` | Variable derivada: 100 × adjudicación / base; no es recaudo efectivo |

Los CSV compartidos se conservan intactos. Los archivos regenerados se guardan en resultados. Verificar condiciones de uso de la fuente antes de difusión pública. El análisis de sensibilidad no reemplaza la auditoría documental de precios. No se eliminan extremos por su signo ni se imputan valores en la selección preliminar.
