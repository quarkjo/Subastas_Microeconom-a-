# Equivalencia de ingresos en la enajenación de bienes del Estado colombiano

**Proyecto M2 · Microeconomía II · Universidad Nacional de Colombia · 2026-II**

Mateo Sanchez Lopez · Germán Andrés Medina Muñoz · María José Beltrán Losada

Periodo de análisis: publicaciones entre 2020 y 2026 (año 2026 parcial). Versión de trabajo para la entrega final. Actualización de la documentación: 15 de diciembre de 2026.

## 1. Pregunta de investigación e hipótesis

¿Cómo difiere el precio de adjudicación relativo al precio base entre el sobre cerrado y la subasta ascendente en las enajenaciones del SECOP II, 2020–2026, según la naturaleza económica del bien?

El teorema de equivalencia de ingresos proporciona un punto de referencia: en el modelo clásico de valores privados independientes, postores simétricos y neutrales al riesgo, con la misma regla de asignación y la misma utilidad esperada del tipo de valoración más bajo, los mecanismos generan el mismo ingreso esperado. Se mantiene comparable el número de postores y la regla de reserva. La aversión al riesgo y la información interdependiente pueden generar diferencias bajo supuestos específicos.

Las hipótesis de la propuesta son que el sobre cerrado podría generar un mayor precio relativo en bienes de uso directo (aproximación a valores privados) y la subasta ascendente en bienes de reventa (aproximación a valoraciones con un componente común). Los bienes indeterminados no tienen una predicción direccional específica. Estas categorías son aproximaciones, no mediciones directas de las valoraciones.

La comparación empírica emplea medianas, conforme a la recomendación del profesor, y no la media planteada inicialmente. No se estima una regresión ni se identifica un efecto causal. La razón de precios adjudicados no mide directamente el ingreso esperado del teorema ni el dinero efectivamente recibido por el Estado.

## 2. Datos y trazabilidad

- Fuente: SECOP II – Procesos de Contratación, Colombia Compra Eficiente: <https://www.datos.gov.co/d/p6dx-8zbt>.
- API: <https://www.datos.gov.co/resource/p6dx-8zbt.json>.
- Descarga inicial: 7 de diciembre de 2026, según el registro del equipo. Corte de referencia del trabajo: 14 de diciembre de 2026; no implica una nueva descarga de la API en esa fecha.
- Filtro de extracción registrado: `upper(modalidad_de_contratacion) like '%ENAJEN%'`.
- Modalidades: Enajenación de bienes con sobre cerrado y Enajenación de bienes con subasta.

### Archivos principales

| Archivo (en `datos/`) | Filas | Función |
|---|---:|---|
| `M2_secop_limpio.csv` | 350, según registro de extracción; 326 dentro del periodo | Análisis de competencia y precios relativos registrados |
| `M2_bitacora_integrada_v12.csv` | 180 | Trazabilidad de los procedimientos con competencia potencial, alertas, correcciones y muestras alternativas |
| `M2_base_analisis_v12.csv` | 79 | Muestra principal depurada para comparación de modalidades |

El histórico conserva, entre otros, la descarga inicial de 1.430 registros (`M2_secop_original.csv`) y las versiones de revisión. La ruta exacta de cada archivo histórico puede consultarse en la carpeta `historico_M2/`.

### Selección y limpieza

| Etapa | Observaciones | Criterio |
|---|---:|---|
| Extracción inicial | 1.430 | Modalidades de enajenación |
| Base limpia inicial | 350 | Adjudicación y precios registrados positivos |
| Periodo de estudio | 326 | Publicación entre 2020 y 2026 |
| Competencia potencial | 180 | Al menos dos proveedores registrados |
| Muestra principal | 79 | Filtros de comparabilidad monetaria, lotes, contratos, competencia documentada cuando disponible y revisión selectiva de expedientes |
| Sensibilidad contractual | 110 | Especificación alternativa con controles contractuales menos restrictivos |
| Sensibilidad por etapa final | 74 | Especificación alternativa que excluye casos adicionales con dudas sobre la etapa final |

Las muestras de sensibilidad son alternativas analíticas, no pasos sucesivos de un único filtro. Los filtros y las decisiones por procedimiento se conservan en la bitácora v12 y en el histórico. Se revisaron posibles diferencias entre precios por unidad y precios totales, cantidades, impuestos, lotes y valores contractuales, además de la participación documentada. Los documentos permitieron conservar algunos casos extremos justificados y separar otros sin comparabilidad suficiente. No todos los casos fueron validados documentalmente. Según el recuento de revisión del equipo, ocho de los 79 tienen habilitación de al menos dos oferentes documentada; en los demás se utiliza la aproximación de proveedores registrados sin evidencia suficiente de competencia efectiva.

La muestra principal contiene VRA iguales o superiores al 100 %. No debe interpretarse como una propiedad general de todas las ventas. Los criterios fueron desarrollados iterativamente tras explorar los datos y pueden inducir sesgo de selección. La muestra contractual conserva siete observaciones inferiores al 100 %. Las muestras alternativas no eliminan por sí solas los problemas de medición.

### Variables

| Campo | Uso |
|---|---|
| `id_del_proceso` | Identificador del procedimiento |
| `nombre_del_procedimiento` | Descripción para revisión del objeto |
| `modalidad_de_contratacion` | Mecanismo registrado |
| `codigo_principal_de_categoria` | Clasificación UNSPSC registrada |
| `estado_resumen` | Estado publicado; no identifica por sí solo todos los desiertos |
| `entidad`, `departamento_entidad` | Entidad y departamento de la entidad, no necesariamente ubicación del bien |
| `fecha_de_publicacion_del` | Fecha de publicación, no necesariamente fecha de venta |
| `precio_base` | Precio base registrado, sujeto a comparabilidad de unidades |
| `valor_total_adjudicacion` | Valor adjudicado registrado, sujeto a comparabilidad |
| `proveedores_unicos_con` | Indicador de proveedores registrados; aproximación a competencia potencial |
| `recaudo_relativo` | Razón original: 100 × valor adjudicado / precio base |
| `vra_original_conservado` | Razón original preservada en la bitácora |
| `vra_analisis_pct` | Razón empleada en el análisis depurado, con correcciones documentadas cuando corresponde |
| `grupo_economico` | Uso directo potencial, reventa o aprovechamiento, indeterminado |

VRA = 100 × valor adjudicado comparable / precio base comparable. Un VRA de 112 % indica una adjudicación 12 % superior a su base. No es una medida de recaudo efectivo, rentabilidad ni ingreso esperado.

## 3. Exploración histórica y análisis definitivo

La exploración inicial descrita en el README del equipo incluyó diagnósticos de valores extremos, una submuestra de 61 procedimientos de chatarra, ventanas exploratorias de acotamiento (50–500 %, 80–300 % y 100–200 %), categorías UNSPSC comunes y simulaciones con 2–12 postores. Esa etapa motivó la elección de la mediana y la revisión de unidades, pero sus resultados no deben confundirse con los de la muestra final. Los scripts históricos y sus archivos se conservan como respaldo, no como parte de la secuencia mínima de reproducción.

La versión definitiva utiliza cuatro scripts principales (19–22). Se compara la mediana del VRA de sobre cerrado menos la de subasta ascendente (diferencia en puntos porcentuales). Se emplea una prueba bilateral de permutación de etiquetas, con 10.000 permutaciones y semilla 42. Es un contraste exploratorio sujeto a intercambiabilidad; no equivale a una prueba causal ni a una prueba formal de equivalencia.

### Resultados de referencia (muestra principal)

| Grupo | n sobre | n subasta | Mediana sobre (%) | Mediana subasta (%) | Diferencia (p.p.) | Valor p |
|---|---:|---:|---:|---:|---:|---:|
| General | 28 | 51 | 111,56 | 112,15 | -0,5938 | 0,8264 |
| Uso directo potencial | 9 | 28 | 103,62 | 112,31 | -8,6877 | 0,4501 |
| Reventa o aprovechamiento | 4 | 4 | 392,51 | 138,76 | 253,7482 | 0,3129 |
| Indeterminado | 15 | 19 | 111,58 | 110,22 | 1,3532 | 1,0000 |

Las diferencias se calculan antes de redondear las medianas. No se rechaza la hipótesis nula de los contrastes al 5 %, bajo sus supuestos. Esto no demuestra equivalencia. Los signos en uso directo y reventa son opuestos a las hipótesis direccionales de la propuesta, con evidencia inferencial limitada y especial sensibilidad de reventa a la selección.

En los 326 procedimientos del periodo, 15 tienen cero proveedores registrados, 131 tienen uno y 180 tienen dos o más. El 44,79 % registra como máximo uno; cero registrados puede reflejar problemas de reporte. Con un registrado, la mediana agregada del VRA es 100 %. Se trata de una asociación descriptiva compatible con el papel de la competencia y la reserva, no de una estimación de su efecto causal.

### Simulación Monte Carlo definitiva

Se generan valoraciones privadas independientes uniformes entre 0 y 100; 100.000 simulaciones por escenario, semilla 42 y 1, 2 y 5 postores. Los formatos idealizados son primer precio (sobre cerrado) y subasta inglesa aproximada por segundo precio. No reproducen íntegramente las reglas colombianas, que pueden incluir mejoras posteriores y otras condiciones.

| Experimento | Supuestos adicionales | Resultado |
|---|---|---|
| A | Neutralidad al riesgo, reserva 0 | Ingresos promedio aproximadamente equivalentes |
| B | Neutralidad al riesgo, reserva 20 | Ingresos aproximadamente equivalentes, incluidos ingresos positivos esperados con un postor |
| C | Aversión al riesgo (utilidad de excedente con exponente 0,5), reserva 20 | Mayor ingreso promedio en primer precio con 2 y 5 postores en este modelo |

Son ejercicios hipotéticos, no calibrados al SECOP II. Los ingresos medios simulados incluyen cero cuando no hay venta; los VRA empíricos son precios relativos de adjudicaciones observadas. No se pueden comparar directamente ambas magnitudes ni atribuir la brecha empírica a aversión al riesgo sin observar preferencias u otra evidencia.

## 4. Organización de la entrega técnica

```text
M2_portable/
├── README.md
├── LEAME.txt
├── requirements.txt
├── datos/
│   ├── M2_secop_limpio.csv
│   ├── M2_bitacora_integrada_v12.csv
│   └── M2_base_analisis_v12.csv
├── semana14_mecanismos/
│   ├── 19_analisis_descriptivo_M2.py
│   ├── 20_contraste_estadistico_M2.py
│   ├── 21_simulacion_subastas_M2.py
│   └── 22_graficas_M2.py
├── figuras/M2/
├── resultados_M2/
├── historico_M2/
├── evidencia_documental_M2/
└── declaraciones_IA/
```

Estructura prevista para la entrega, con README, LEAME y declaraciones individuales pendientes de integración o revisión según corresponda. Los 48 archivos del histórico y 56 de evidencia (55 PDF y un índice documental, según inventario del equipo) fueron copiados a la carpeta portable y verificados mediante SHA-256. Se preserva la carpeta original. Los datos consolidados son insumos: los cuatro scripts activos no necesitan ejecutar el histórico ni conectarse a SECOP II para reproducir los resultados finales.

## 5. Instrucciones de ejecución

Entorno de prueba local registrado: Windows de 64 bits, Python 3.15.2, pandas 3.1.2, numpy 2.5.5 y matplotlib 3.11.2. Estas versiones provienen de la consola del equipo. Se recomienda replicar el entorno probado; la compatibilidad de otras versiones o sistemas todavía debe verificarse.

1. Descomprimir el proyecto y abrir en Positron la carpeta que contiene `datos/`, `semana14_mecanismos/` y `requirements.txt`.
2. Confirmar en la consola de Python que el directorio de trabajo es esa carpeta:

   ```python
   from pathlib import Path
   print(Path.cwd())
   ```

3. Instalar las dependencias en el entorno de la consola:

   ```python
   %pip install -r requirements.txt
   ```

4. Ejecutar los scripts en este orden, desde la raíz:

   ```python
   %run semana14_mecanismos/19_analisis_descriptivo_M2.py
   %run semana14_mecanismos/20_contraste_estadistico_M2.py
   %run semana14_mecanismos/21_simulacion_subastas_M2.py
   %run semana14_mecanismos/22_graficas_M2.py
   ```

| Script | Salida |
|---|---|
| 19 | Validación y tablas descriptivas en consola: modalidades, grupos, competencia y sensibilidad |
| 20 | Diferencias de medianas y valores p en consola |
| 21 | `resultados_M2/M2_resultados_simulacion.csv` y resultados en consola |
| 22 | Cuatro imágenes PNG en `figuras/M2/` |

Figuras: `01_competencia.png`, `02_modalidades_bienes.png`, `03_sensibilidad.png`, `04_simulaciones.png`. Volver a ejecutar puede reemplazar los archivos generados. Si se requiere conservar una versión anterior de las salidas, realizar la prueba sobre una copia. No ejecutar los scripts históricos indiscriminadamente.

## 6. Reproducibilidad y limitaciones

Los cuatro scripts se ejecutaron satisfactoriamente en una carpeta independiente del proyecto original, en el mismo computador y con un entorno de Python recién configurado. Las cifras descriptivas, los valores p y las simulaciones reportadas coincidieron con las originales; los cuatro PNG fueron generados. El ZIP mínimo de prueba también se creó y su integridad se comprobó.

**Pendiente:** prueba en otro computador. La reproducción de los resultados desde los CSV consolidados no equivale a reconstruir íntegramente la extracción y depuración histórica desde cero. Algunas etapas originales presentan vacíos; en particular, el script histórico 11 original no se conserva íntegro (archivo vacío), y existe una reconstrucción parcial de las versiones v5/v6 a partir de archivos conservados, que no debe presentarse como el código original. Los archivos de respaldo se incluyen para trazabilidad, no como garantía de una cadena completa ejecutable.

Además de los problemas de unidades y selección, las comparaciones enfrentan competencia efectiva desconocida, clasificación económica imperfecta, diferencias institucionales entre mecanismos, selección no aleatoria de modalidad y escaso tamaño de algunos grupos. No se identifica causalidad ni se demuestra el teorema empíricamente.

## 7. Referencias y transparencia académica

- Colombia Compra Eficiente. SECOP II – Procesos de Contratación. Datos abiertos (enlaces en sección 2).
- Decreto 1082 de 2015, sección de enajenación de bienes del Estado. Consultar las reglas aplicables a cada procedimiento y su vigencia.
- Jehle, G. A. y Reny, P. J. (2011). *Advanced Microeconomic Theory*, 3.ª ed. Pearson.
- Hernández Lasso, H. Material docente de Microeconomía II, semana 14 (2026-II): `01_subastas.py` y `03_secop_subasta_inversa.py`. Repositorio: <https://github.com/hhernandezl-eco/Microeconomia_II>.
- Referencias de la propuesta que deben quedar consolidadas en el artículo: Myerson (1981), Riley y Samuelson (1981), Milgrom y Weber (1982), Che y Gale (1998), según los argumentos efectivamente utilizados.

Las contribuciones y usos de IA se declaran individualmente en el documento académico, con respaldo ampliado en `declaraciones_IA/` cuando corresponda. Revisar condiciones de uso de la fuente y posibles datos personales de los expedientes antes de difundir públicamente el respaldo documental.

*Revisión técnica propuesta sobre el README del equipo. Antes de la entrega, validar con los tres autores los datos históricos, la versión final de las referencias, las declaraciones y el resultado de la prueba externa.*

## Trazabilidad y transparencia de la investigacion

### Historico de investigacion

La carpeta historico_M2 conserva 48 archivos correspondientes al proceso de depuracion, revision documental y construccion de las bases de datos.

Incluye scripts anteriores, bases intermedias y registros de reconstruccion.

El script 11 original se encuentra vacio. Las versiones v5 y v6 fueron reconstruidas posteriormente utilizando los archivos conservados.

Por tanto, el historico documenta el desarrollo de la investigacion, pero no constituye una cadena de reproduccion automatica completa desde los datos originales.

### Evidencia documental

La carpeta evidencia_documental_M2 contiene el indice de los documentos consultados durante la revision de los procedimientos del SECOP II.

Los PDF completos se conservan en el proyecto local.

### Declaraciones de uso de inteligencia artificial

La carpeta declaraciones_IA contiene las declaraciones individuales sobre las contribuciones academicas y el uso de herramientas de IA.

Las declaraciones de los demas integrantes se incorporaran cuando esten disponibles y autorizadas.

### Reproduccion de resultados

La ruta oficial de reproduccion continua siendo la ejecucion de los scripts 19, 20, 21 y 22 sobre las bases consolidadas.

La incorporacion del historico no modifica la muestra principal de 79 observaciones ni los resultados de la investigacion.

