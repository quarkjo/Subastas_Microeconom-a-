# Equivalencia de ingresos en la enajenación de bienes del Estado colombiano

**Proyecto M2 · Microeconomía II · Universidad Nacional de Colombia · 2026-II**

Mateo Sanchez Lopez · Germán Andrés Medina Muñoz · María José Beltrán Losada

Periodo de análisis: publicaciones entre 2020 y 2026 (año 2026 parcial). Versión de entrega final. Actualización de la documentación: 16 de diciembre de 2026.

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
Repositorio/
|-- README.md
|-- LEAME.txt
|-- requirements.txt
|-- ejecutar_M2.py
|-- datos/
|   |-- M2_secop_limpio.csv
|   |-- M2_bitacora_integrada_v12.csv
|   |-- M2_base_analisis_v12.csv
|-- semana14_mecanismos/
|   |-- 19_analisis_descriptivo_M2.py
|   |-- 20_contraste_estadistico_M2.py
|   |-- 21_simulacion_subastas_M2.py
|   |-- 22_graficas_M2.py
|-- figuras/M2/
|-- resultados_M2/
|-- historico_M2/
|-- evidencia_documental_M2/
|-- reproducibilidad/
```

El repositorio contiene una única versión activa del
proyecto. Los datos consolidados permiten reproducir
los resultados sin volver a consultar la API del SECOP II.

El histórico conserva 48 archivos de etapas anteriores.
El índice documental identifica los expedientes revisados.
Los PDF completos se conservan en el proyecto local.

## 5. Instrucciones de ejecución

Descargar el repositorio mediante Code > Download ZIP,
descomprimirlo y abrir la carpeta principal en Positron.

Desde la terminal, instalar las dependencias:

```powershell
python -m pip install -r requirements.txt
```

Ejecutar toda la investigación:

```powershell
python ejecutar_M2.py
```

El ejecutor identifica automáticamente la raíz del
proyecto y ejecuta los cuatro scripts en orden.
Si alguno falla, detiene la ejecución.

| Script | Resultado |
|---|---|
| 19 | Validación y estadísticas descriptivas |
| 20 | Contrastes estadísticos |
| 21 | Simulaciones y archivo CSV |
| 22 | Generación de cuatro gráficas |

Las estadísticas aparecen en la terminal.
Las simulaciones se guardan en `resultados_M2/`
y las gráficas en `figuras/M2/`.

Las figuras generadas son:

- `01_competencia.png`
- `02_modalidades_bienes.png`
- `03_sensibilidad.png`
- `04_simulaciones.png`

El ejecutor utiliza Matplotlib en modo no interactivo.
Las advertencias FigureCanvasAgg no impiden guardar
las figuras.

Volver a ejecutar puede reemplazar las salidas anteriores.
No es necesario ejecutar los scripts históricos.

### Entorno validado

| Componente | Versión |
|---|---|
| Python | 3.15.2 |
| pandas | 3.1.2 |
| numpy | 2.5.5 |
| matplotlib | 3.11.2 |
| python-dateutil | 4.0.0 |
| packaging | 26.4 |

El archivo `requirements.txt` contiene las dependencias
principales y sus rangos de versiones.

Las versiones exactas instaladas durante la prueba limpia
en Windows se conservan en
`reproducibilidad/requirements_windows.txt`.


## 6. Reproducibilidad y limitaciones

El 16 de diciembre de 2026 se verificó la ejecución
de los cuatro scripts en Windows mediante un entorno
virtual nuevo, instalando únicamente las dependencias
indicadas en requirements.txt.

La comprobación pip check no reportó conflictos.
Se reprodujeron las estadísticas descriptivas,
los contrastes, los tres experimentos de simulación
y las cuatro gráficas.

Los cuatro scripts también se ejecutaron individualmente
en Google Colab sobre la estructura anterior del proyecto,
obteniendo los mismos resultados numéricos.

La carpeta reproducibilidad/Majo conserva las capturas
de las pruebas realizadas por una integrante del equipo,
incluidos los problemas de ejecución identificados.

Estas pruebas respaldan la reproducibilidad desde las
bases consolidadas, pero no garantizan compatibilidad
con cualquier versión de Python o sistema operativo.


La reproducción de los resultados desde los CSV consolidados no equivale a reconstruir íntegramente la extracción y depuración histórica desde cero. Algunas etapas originales presentan vacíos; en particular, el script histórico 11 original no se conserva íntegro (archivo vacío), y existe una reconstrucción parcial de las versiones v5/v6 a partir de archivos conservados, que no debe presentarse como el código original. Los archivos de respaldo se incluyen para trazabilidad, no como garantía de una cadena completa ejecutable.

Además de los problemas de unidades y selección, las comparaciones enfrentan competencia efectiva desconocida, clasificación económica imperfecta, diferencias institucionales entre mecanismos, selección no aleatoria de modalidad y escaso tamaño de algunos grupos. No se identifica causalidad ni se demuestra el teorema empíricamente.

## 7. Referencias y transparencia académica

- Colombia Compra Eficiente. SECOP II – Procesos de Contratación. Datos abiertos (enlaces en sección 2).
- Decreto 1082 de 2015, sección de enajenación de bienes del Estado. Consultar las reglas aplicables a cada procedimiento y su vigencia.
- Jehle, G. A. y Reny, P. J. (2011). *Advanced Microeconomic Theory*, 3.ª ed. Pearson.
- Hernández Lasso, H. Material docente de Microeconomía II, semana 14 (2026-II): `01_subastas.py` y `03_secop_subasta_inversa.py`. Repositorio: <https://github.com/hhernandezl-eco/Microeconomia_II>.
- Referencias de la propuesta que deben quedar consolidadas en el artículo: Myerson (1981), Riley y Samuelson (1981), Milgrom y Weber (1982), Che y Gale (1998), según los argumentos efectivamente utilizados.

Las contribuciones y usos de IA se declaran individualmente en el documento académico. Revisar condiciones de uso de la fuente y posibles datos personales de los expedientes antes de difundir públicamente el respaldo documental.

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

### Reproduccion de resultados

La ruta oficial de reproduccion es python ejecutar_M2.py, que ejecuta los scripts 19, 20, 21 y 22 sobre las bases consolidadas.

La incorporacion del historico no modifica la muestra principal de 79 observaciones ni los resultados de la investigacion.


