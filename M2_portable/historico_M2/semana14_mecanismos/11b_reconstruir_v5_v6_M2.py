"""Reconstruccion retrospectiva M2: v4 -> v5 -> v6.
NO es el codigo original perdido ni una nueva revision de expedientes.
Las columnas nuevas y 13 diferencias de representacion decimal se recuperaron
comparando las instantaneas CSV conservadas. Las decisiones se reproducen,
no se vuelven a inferir desde los PDF. La clasificacion proviene de la v5;
el script 10 conserva sus reglas originales.
Guardar en historico_M2/semana14_mecanismos/ y ejecutar desde Positron.
No modifica originales. Escribe solo en historico_M2/reconstruccion_v5_v6/.
Requiere Python, sin bibliotecas externas.
"""
from pathlib import Path
import csv
import hashlib
import io

HUELLAS = {'v4': '94e34b4a180f442c5668e5fd9ef1733768f496d3a9af02022569a72cf69cb8b0', 'v5': '946857889f2b6a6eba3e2bb47b58056a832264b7ddb7efb2226d1930031fbdd2', 'v6': '21ee517a268d9a118022ec49a3aea5f1d584b7b53976b88064c90c22172091c0'}

COLUMNAS_V5 = ['grupo_economico', 'subgrupo_economico', 'evidencia_clasificacion', 'validacion_pdf_v5', 'precio_base_doc_v5', 'precio_final_doc_v5', 'unidad_doc_v5', 'habilitados_doc_v5', 'decision_doc_v5', 'fuentes_pdf_v5', 'hallazgo_pdf_v5', 'pendiente_pdf_v5', 'ratio_doc_pct_v5', 'muestra_provisional_v5']

COLUMNAS_V6 = ['validacion_pdf_v6', 'precio_base_doc_v6', 'precio_final_doc_v6', 'unidad_doc_v6', 'habilitados_doc_v6', 'decision_doc_v6', 'fuentes_pdf_v6', 'hallazgo_pdf_v6', 'pendiente_pdf_v6', 'ratio_doc_pct_v6', 'muestra_provisional_v6']

AJUSTES_DECIMALES_V5 = {'CO1.REQ.1533613': {'diferencia_con_total_documental': '-0.3499984741210937'},
 'CO1.REQ.1602952': {'diferencia_abs_cop': '0.3000000000465661'},
 'CO1.REQ.2269467': {'diferencia_con_total_documental': '-0.3999996185302734'},
 'CO1.REQ.2294711': {'recaudo_relativo': '186.3228571428572', 'vra_original_conservado': '186.3228571428572'},
 'CO1.REQ.3324072': {'diferencia_con_total_documental': '442903.3600006104'},
 'CO1.REQ.5027425': {'diferencia_con_total_documental': '-0.1599998474121093'},
 'CO1.REQ.5310238': {'diferencia_con_total_documental': '0.3999996185302734'},
 'CO1.REQ.6552844': {'diferencia_abs_cop': '0.2000000001862645'},
 'CO1.REQ.6660772': {'diferencia_abs_cop': '0.4499999999534338'},
 'CO1.REQ.7127524': {'diferencia_con_total_documental': '0.1999998092651367'},
 'CO1.REQ.7169928': {'diferencia_abs_cop': '0.300000000745058'},
 'CO1.REQ.9133754': {'diferencia_abs_cop': '109496.91000000016'}}

REGISTRO_V5 = {
    'CO1.REQ.10152137': ('Uso directo potencial', 'Activo durable o productivo', 'automotores', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10297693': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10305100': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10380773': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10395705': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10416512': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10451549': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10502806': ('Uso directo potencial', 'Activo durable o productivo', 'maquinaria', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10517310': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10521004': ('Uso directo potencial', 'Activo durable o productivo', 'terreno', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10539792': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'material ferroso', 'Validado_indice_precios_unitarios', '19145.0', '19970.0', 'Suma de precios COP/kg de seis materiales', '', 'Separar_indice_unitario', 'Estudios previos INV-SA-011-2026, pp. 4-5 y 22; pliego definitivo, pp. 13 y 23; clausulado 260727086, pp. 1-3', 'Total oficial de precios unitarios: 19145 y 19970. No son ingresos totales ni precio de lote; cantidades reales variables. Precios mínimos individuales impresos redondeados suman 19146.', 'Acta de adjudicación y cantidades efectivas por material; para análisis de ingresos, precios base por material con precisión suficiente.', '104.309219117263', 'False'),
    'CO1.REQ.10579379': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10673282': ('Uso directo potencial', 'Activo durable o productivo', 'inmueble', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10701204': ('Indeterminado', 'Lote mixto no especificado', 'bajas y camioneta', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10772032': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10852540': ('Uso directo potencial', 'Activo durable o productivo', 'automotor', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10875640': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10876687': ('Uso directo potencial', 'Activo durable o productivo', 'parqueaderos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11099131': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.11107387': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11159533': ('Indeterminado', 'Activo con destino incierto', 'vehiculos; obsoletos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.11201843': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11219231': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11245504': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarrizacion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1177545': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarrizacion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1194764': ('Uso directo potencial', 'Activo durable o productivo', 'equipos ferreos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1244649': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1385174': ('Uso directo potencial', 'Activo durable o productivo', 'inmuebles', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1520052': ('Indeterminado', 'Activo con destino incierto', 'aeronaves; fuselaje', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1533613': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1587255': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Validado_lote_completo', '2250325.0', '2510000.0', 'COP/lote', '', 'Recuperar_provisional', 'Estudios previos venta de chatarra, pp. 2-4; contrato CO1.PCCNTR.2007401, pp. 1-2; pliego MC-043-2020, pp. 15-16', 'Un lote como cuerpo cierto; precios comparables; bienes para reciclaje/reproceso. El pliego permite una mejora de oferta.', 'Acta de evaluación/adjudicación para verificar número de habilitados.', '111.53944430248964', 'True'),
    'CO1.REQ.1590906': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1602952': ('Indeterminado', 'Destino alternativo', 'o venta publica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1639208': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1664577': ('Uso directo potencial', 'Activo durable o productivo', 'inmuebles', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1901738': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1908510': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2134556': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegradora', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2139832': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2153326': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2157644': ('Uso directo potencial', 'Activo durable o productivo', 'automotores', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2164579': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2242914': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegracion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2269467': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2273697': ('Uso directo potencial', 'Activo durable o productivo', 'inmuebles', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2293760': ('Indeterminado', 'Destino alternativo', 'o venta publica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2294711': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2312001': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2369855': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2372587': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2376800': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2390689': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2429666': ('Uso directo potencial', 'Activo durable o productivo', 'automotores', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2469024': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2498798': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2502591': ('Uso directo potencial', 'Activo durable o productivo', 'inmuebles', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2519230': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2933837': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2941225': ('Uso directo potencial', 'Activo durable o productivo', 'renault', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2941473': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3003089': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3015388': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3048351': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3054643': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3056302': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'clasificacion de residuos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3107393': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Pendiente_sin_PDF', '', '', '', '', 'Mantener_pendiente', 'No se recibieron PDF del proceso 040-DIGAU-2022 en este lote.', 'No hay validación primaria nueva.', 'Estudio previo y resolución de adjudicación; revisar terminación anticipada.', '', 'True'),
    'CO1.REQ.3135790': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3198717': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3204870': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3208831': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Pendiente_sin_PDF', '', '', '', '', 'Mantener_pendiente', 'No se recibieron PDF del proceso de Beneficencia de Cundinamarca en este lote.', 'No hay validación primaria nueva.', 'Estudios previos y resolución de adjudicación o contrato.', '', 'True'),
    'CO1.REQ.3217333': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3232814': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3263056': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Validado_lote_completo', '8042666.64', '8042666.64', 'COP/lote', '1.0', 'Separar_competencia_efectiva', 'Resolución 2276 de 12/09/2022, pp. 1-5; contrato CO1.PCCNTR.4017645, pp. 1-2; acta de suspensión, pp. 1-3', 'Tres propuestas iniciales, una habilitada. Adjudicación al mínimo. Suspensión histórica no invalida el precio inicial; no prueba recaudo.', 'Ninguno para precio inicial y número de habilitados; pago efectivo no verificado.', '100.0', 'False'),
    'CO1.REQ.3270509': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3280960': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3292105': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3324072': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3436124': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'material ferroso', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3462729': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3523912': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3548170': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3641250': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3644135': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3658602': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3665604': ('Uso directo potencial', 'Activo durable o productivo', 'tractor', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3851733': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4019380': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4181570': ('Uso directo potencial', 'Activo durable o productivo', 'retroexcavadora', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4181575': ('Uso directo potencial', 'Activo durable o productivo', 'volqueta', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4246633': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4340429': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4354644': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4398873': ('Uso directo potencial', 'Activo durable o productivo', 'inmuebles', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4405963': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4439417': ('Indeterminado', 'Activo con destino incierto', 'vehiculos; inservibles', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4442228': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4442701': ('Uso directo potencial', 'Activo durable o productivo', 'automotores', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4445154': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4542597': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4562232': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4624072': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4679188': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarrizables', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4809416': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4836849': ('Indeterminado', 'Activo con destino incierto', 'vehiculos; en abandono', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4854834': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5007387': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5027425': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5041909': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5094760': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5099927': ('Uso directo potencial', 'Activo durable o productivo', 'inmueble', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5112201': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegracion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5157962': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5158229': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5225137': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5261467': ('Indeterminado', 'Destino alternativo', 'o venta publica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5296760': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5310238': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5314038': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarrizar', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5384326': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegracion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5398927': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5404232': ('Uso directo potencial', 'Activo durable o productivo', 'inmueble', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5845819': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5971307': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6140838': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6276853': ('Indeterminado', 'Destino alternativo', 'o venta publica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6329021': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6379003': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6552844': ('Indeterminado', 'Destino alternativo', 'o venta publica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6607388': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6660772': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6713483': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'reciclaje', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6806466': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6854751': ('Indeterminado', 'Activo con destino incierto', 'maquinaria; improductivos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6869970': ('Uso directo potencial', 'Activo durable o productivo', 'camion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6915247': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6999311': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7015622': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7050614': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7071042': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7102380': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegracion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7127524': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7169928': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7179644': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7217190': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7241208': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7252769': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7386976': ('Uso directo potencial', 'Activo durable o productivo', 'automotores', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7472062': ('Uso directo potencial', 'Activo durable o productivo', 'terreno', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7851566': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7868519': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7868941': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7991004': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8155157': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8359100': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8372243': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8410511': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarrizacion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8459534': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'material ferroso', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8533219': ('Uso directo potencial', 'Activo durable o productivo', 'retroexcavadora', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8586108': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8729426': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculo', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8764411': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegracion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8782369': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8787480': ('Uso directo potencial', 'Activo durable o productivo', 'automovil', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8888311': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8921695': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegracion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8950952': ('Uso directo potencial', 'Activo durable o productivo', 'ambulancia', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9091446': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9110657': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarrizacion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9133754': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'destruccion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9139166': ('Indeterminado', 'Destino alternativo', 'o venta publica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9246440': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'desintegracion', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9248572': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9256573': ('Uso directo potencial', 'Activo durable o productivo', 'automotores', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9348639': ('Reventa o aprovechamiento', 'Comercializacion', 'aguardiente', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9354324': ('Uso directo potencial', 'Activo durable o productivo', 'maquinaria', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9375368': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculosneira', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9408984': ('Uso directo potencial', 'Activo durable o productivo', 'vehiculos', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9492237': ('Reventa o aprovechamiento', 'Recuperacion de materiales', 'chatarra', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9527934': ('Uso directo potencial', 'Activo durable o productivo', 'inmueble', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9568437': ('Indeterminado', 'Descripcion insuficiente', 'Sin evidencia textual especifica', 'Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
}

REGISTRO_V6 = {
    'CO1.REQ.10152137': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10297693': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10305100': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10380773': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10395705': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10416512': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10451549': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10502806': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10517310': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10521004': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10539792': ('Validado_indice_precios_unitarios', '19145.0', '19970.0', 'Suma de precios COP/kg de seis materiales', '', 'Separar_indice_unitario', 'Estudios previos INV-SA-011-2026, pp. 4-5 y 22; pliego definitivo, pp. 13 y 23; clausulado 260727086, pp. 1-3', 'Total oficial de precios unitarios: 19145 y 19970. No son ingresos totales ni precio de lote; cantidades reales variables. Precios mínimos individuales impresos redondeados suman 19146.', 'Acta de adjudicación y cantidades efectivas por material; para análisis de ingresos, precios base por material con precisión suficiente.', '104.309219117263', 'False'),
    'CO1.REQ.10579379': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10673282': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10701204': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10772032': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10852540': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.10875640': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.10876687': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11099131': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.11107387': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11159533': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.11201843': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11219231': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.11245504': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1177545': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1194764': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1244649': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1385174': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1520052': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1533613': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1587255': ('Validado_lote_completo', '2250325.0', '2510000.0', 'COP/lote', '', 'Recuperar_provisional', 'Estudios previos venta de chatarra, pp. 2-4; contrato CO1.PCCNTR.2007401, pp. 1-2; pliego MC-043-2020, pp. 15-16', 'Un lote como cuerpo cierto; precios comparables; bienes para reciclaje/reproceso. El pliego permite una mejora de oferta.', 'Acta de evaluación/adjudicación para verificar número de habilitados.', '111.53944430248964', 'True'),
    'CO1.REQ.1590906': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1602952': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1639208': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1664577': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.1901738': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.1908510': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2134556': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2139832': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2153326': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2157644': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2164579': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2242914': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2269467': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2273697': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2293760': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2294711': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2312001': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2369855': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2372587': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2376800': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2390689': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2429666': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2469024': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2498798': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2502591': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2519230': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2933837': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.2941225': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.2941473': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3003089': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3015388': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3048351': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3054643': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3056302': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3107393': ('Validado_lote_completo_y_habilitacion', '17230248', '26153000', 'Lote completo de 31 vehículos para chatarrización; ambos valores con IVA incluido', '2', 'Incluir_competencia_documentada', 'ESTUDIO PREVIO DEFINITIVO.pdf, pp. 14-17 y 40; 16. RESOLUCION DE ADJUDICACION 040-2022-1-1.pdf (Resolución 048 de 2022), pp. 1-3', 'Tres ofertas recibidas, dos habilitadas. Ofertas iniciales 17.500.000 y 19.000.000; mejora única a 26.153.000 y 24.000.000. Precio mínimo y adjudicación coinciden con SECOP II.', 'Revisar eventual terminación anticipada o liquidación si se desea medir ingreso efectivamente recibido; no invalida por sí sola la adjudicación.', '151.78539507962972', 'True'),
    'CO1.REQ.3135790': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3198717': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3204870': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3208831': ('Validacion_parcial_base_y_unidad', '10000000', '', 'Lote completo de 35.383 elementos destinados a chatarrización', '', 'Mantener_provisional_pendiente_adjudicacion', '1. ESTUDIOS PREVIOS 2022.pdf, pp. 6, 10-12 y 27', 'Precio mínimo documental 10.000.000 por lote completo. Adjudicación y contrato en bases SECOP II: 13.000.000; VRA indicativo 130%; no confirmado en resolución PDF. Tres proveedores registrados, habilitados desconocidos.', 'Resolución de adjudicación o acta de subasta para comprobar precio final y habilitados.', '', 'True'),
    'CO1.REQ.3217333': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3232814': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3263056': ('Validado_lote_completo', '8042666.64', '8042666.64', 'COP/lote', '1.0', 'Separar_competencia_efectiva', 'Resolución 2276 de 12/09/2022, pp. 1-5; contrato CO1.PCCNTR.4017645, pp. 1-2; acta de suspensión, pp. 1-3', 'Tres propuestas iniciales, una habilitada. Adjudicación al mínimo. Suspensión histórica no invalida el precio inicial; no prueba recaudo.', 'Ninguno para precio inicial y número de habilitados; pago efectivo no verificado.', '100.0', 'False'),
    'CO1.REQ.3270509': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3280960': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3292105': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3324072': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3436124': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3462729': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3523912': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3548170': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3641250': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.3644135': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3658602': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3665604': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.3851733': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4019380': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4181570': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4181575': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4246633': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4340429': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4354644': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4398873': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4405963': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4439417': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4442228': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4442701': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4445154': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4542597': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4562232': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4624072': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4679188': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4809416': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.4836849': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.4854834': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5007387': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5027425': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5041909': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5094760': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5099927': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5112201': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5157962': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5158229': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5225137': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5261467': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5296760': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5310238': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5314038': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5384326': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5398927': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.5404232': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5845819': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.5971307': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6140838': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6276853': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6329021': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6379003': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6552844': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6607388': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6660772': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6713483': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.6806466': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6854751': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6869970': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6915247': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.6999311': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7015622': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7050614': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7071042': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7102380': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7127524': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7169928': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7179644': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7217190': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7241208': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7252769': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7386976': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7472062': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7851566': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7868519': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.7868941': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.7991004': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8155157': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8359100': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8372243': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8410511': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8459534': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8533219': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8586108': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8729426': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8764411': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8782369': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8787480': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.8888311': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8921695': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.8950952': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9091446': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9110657': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9133754': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9139166': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9246440': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9248572': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9256573': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9348639': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9354324': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9375368': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9408984': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'True'),
    'CO1.REQ.9492237': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9527934': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
    'CO1.REQ.9568437': ('Sin revisión PDF en esta tanda', '', '', '', '', '', '', '', '', '', 'False'),
}

def sha256(contenido):
    return hashlib.sha256(contenido).hexdigest()


def leer_csv(contenido):
    lector = csv.DictReader(io.StringIO(contenido.decode("utf-8-sig"), newline=""))
    filas = list(lector)
    return lector.fieldnames, filas


def reconstruir(columnas, filas, nuevas, registro, ajustes=None):
    ids = [fila["id_del_proceso"] for fila in filas]
    if len(ids) != 180 or len(set(ids)) != 180 or set(ids) != set(registro):
        raise ValueError("Los identificadores no coinciden con la instantanea historica.")
    if set(columnas) & set(nuevas):
        raise ValueError("Las columnas nuevas ya existen.")
    salida = []
    for fila in filas:
        identificador = fila["id_del_proceso"]
        nueva = fila.copy()
        nueva.update((ajustes or {}).get(identificador, {}))
        nueva.update(dict(zip(nuevas, registro[identificador])))
        salida.append(nueva)
    return columnas + nuevas, salida


def serializar(columnas, filas, salto):
    buffer = io.StringIO(newline="")
    escritor = csv.DictWriter(buffer, fieldnames=columnas, lineterminator=salto)
    escritor.writeheader()
    escritor.writerows(filas)
    return buffer.getvalue().encode("utf-8-sig")


def main():
    historico = Path(__file__).resolve().parent.parent
    origen = historico / "datos" / "M2_bitacora_integrada_v4.csv"
    contenido = origen.read_bytes()
    if sha256(contenido) != HUELLAS["v4"]:
        raise ValueError("La v4 no coincide con la copia auditada. No se escribio nada.")

    c4, r4 = leer_csv(contenido)
    c5, r5 = reconstruir(c4, r4, COLUMNAS_V5, REGISTRO_V5, AJUSTES_DECIMALES_V5)
    c6, r6 = reconstruir(c5, r5, COLUMNAS_V6, REGISTRO_V6)
    resultados = {"v5": serializar(c5, r5, "\n"), "v6": serializar(c6, r6, "\r\n")}

    # Validar ambas salidas antes de escribir archivos.
    for version, datos in resultados.items():
        if sha256(datos) != HUELLAS[version]:
            raise ValueError(f"La reconstruccion {version} no coincide con la huella esperada.")
        original = historico / "datos" / f"M2_bitacora_integrada_{version}.csv"
        if original.exists() and original.read_bytes() != datos:
            raise ValueError(f"La copia local {version} difiere. No se escribio nada.")

    carpeta = historico / "reconstruccion_v5_v6"
    for version, datos in resultados.items():
        destino = carpeta / f"M2_bitacora_integrada_{version}.csv"
        if destino.exists() and destino.read_bytes() != datos:
            raise FileExistsError(f"No se sobrescribira {destino}")
    carpeta.mkdir(exist_ok=True)
    for version, datos in resultados.items():
        destino = carpeta / f"M2_bitacora_integrada_{version}.csv"
        if not destino.exists():
            with destino.open("xb") as archivo:
                archivo.write(datos)
        columnas, filas = leer_csv(datos)
        print(f"{version}: {len(filas)} filas x {len(columnas)} columnas | SHA-256 identico")
    print("RECONSTRUCCION VERIFICADA. Originales intactos.")
    print("Nota: se recuperaron decisiones registradas, no el codigo original ni una nueva auditoria PDF.")
    print("Salida:", carpeta)


if __name__ == "__main__":
    main()
