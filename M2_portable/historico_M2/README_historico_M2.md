# Historial de procesamiento — M2, Microeconomía II

Estado al 14 de diciembre de 2026. Este directorio conserva datos y código de etapas anteriores; no constituye otro proyecto independiente.

## Análisis vigente

Desde la raíz del proyecto, ejecutar `semana14_mecanismos/19_analisis_descriptivo_M2.py` y `semana14_mecanismos/20_contraste_estadistico_M2.py`. Sus tres entradas se encuentran en `datos/`: `M2_secop_limpio.csv`, `M2_bitacora_integrada_v12.csv` y `M2_base_analisis_v12.csv`. Los resultados fueron verificados en Positron después de la reorganización. Los scripts 19 y 20 no requieren ejecutar previamente los programas históricos.

## Cadena histórica

| Etapa | Entrada principal | Resultado / estado |
|---|---|---|
| 05 | Consulta de procesos SECOP II | Datos originales y limpios conservados |
| 06–08 | Base limpia y muestra competitiva | Diagnósticos, competencia y alertas de unidades |
| Integración previa | Procesos, contratos y revisión documental | CSV conservados; no se dispone de todos los generadores |
| 09 | Muestra integrada, contratos electrónicos, bitácora de revisión documental v3 | Bitácora integrada v4 |
| 10 | Bitácora v4 | Clasificación económica; código conservado |
| 11 | Índices de documentos SECOP II | Código original no recuperado; archivo local vacío. Se conserva `M2_documentos_revision.csv` (225 filas, 217 ID de documento únicos). |
| 12 | Índice documental | Descarga de PDF; hubo fallos HTTP 403 y se consultaron expedientes manualmente |
| 11b | Bitácora v4 + registro de decisiones históricas incorporado al código | Reconstrucción retrospectiva de v5 y v6, idénticas a las copias conservadas |
| 13–18 | Bitácora v6 | Revisiones sucesivas v7–v12 y base de análisis v12 |

## Verificación de reproducción

El script `11b_reconstruir_v5_v6_M2.py` fue ejecutado en el computador del investigador: v5 (180 × 74) y v6 (180 × 85) coinciden con las huellas SHA-256 esperadas. Escribe en `reconstruccion_v5_v6/` y no sobrescribe las bases originales.

Se verificó adicionalmente en un entorno temporal con copias de los archivos: partiendo de v4, se ejecutó 11b, se copió la v6 reconstruida al directorio temporal `datos/` y se ejecutaron 13, 14, 15, 16, 17 y 18 en ese orden. Las dos salidas v12 (180 × 185 y 79 × 19) coincidieron byte a byte con las bases consolidadas conservadas.

La reconstrucción 11b registra decisiones obtenidas de las versiones históricas; no es el programa original perdido ni deduce de nuevo las decisiones a partir de los PDF. La comprobación no acredita una reproducción integral desde la descarga original ni una nueva auditoría documental. Subsisten vacíos en las etapas anteriores a v4 y en el código de consulta documental 11.

## Precauciones

- Los scripts históricos usan rutas relativas a `historico_M2/` (directorio de trabajo). No ejecutarlos desde la raíz principal sin revisar sus rutas.
- Para reconstruir, trabajar en una carpeta temporal con copias: varios programas escriben CSV con nombres ya existentes.
- No ejecutar 05 o 12 para obtener las cifras actuales: consultan fuentes externas y las respuestas pueden cambiar.
- Las tres bases activas copiadas aquí son instantáneas de referencia. El análisis vigente utiliza las de la raíz del proyecto.
- Conservar los PDF originales como evidencia independiente de las anotaciones en los scripts.
- Para revertir la reorganización inicial, consultar `manifiesto.json` y devolver los archivos movidos a su origen sin sobrescribir archivos existentes. Las copias de referencia no son movimientos. El script 19 fue editado posteriormente para quitar una carga duplicada; esta edición es intencional.

Se utilizó IA como apoyo para código, reconstrucción retrospectiva y documentación. Las decisiones, supuestos y límites deben ser comprendidos y revisados por los integrantes del grupo.
