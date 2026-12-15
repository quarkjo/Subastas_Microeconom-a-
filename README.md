# M2 - Equivalencia de ingresos en mecanismos de enajenacion de bienes del Estado colombiano

## Version definitiva - Diciembre de 2026

Microeconomia II - Universidad Nacional de Colombia.

La investigacion compara la subasta ascendente y el sobre cerrado utilizando datos del SECOP II para el periodo 2020-2026.

### Version actual del proyecto

La carpeta [M2_portable](./M2_portable) contiene:

- Tres bases de datos consolidadas.
- Muestra principal de 79 observaciones.
- Analisis descriptivo y contraste estadistico.
- Simulaciones de mecanismos de subasta.
- Cuatro figuras de resultados.
- Instrucciones de reproduccion y dependencias.

### Reproduccion

Consultar:

- [README del proyecto](./M2_portable/README.md)
- [Instrucciones de ejecucion](./M2_portable/LEAME.txt)

### Version preliminar

Se conserva la carpeta anterior y su documentacion como registro del desarrollo de la investigacion.

---

## Documentacion de la version preliminar

# Equivalencia de ingresos en la enajenación de bienes del Estado colombiano

**Proyecto M2 · Microeconomía II · Universidad Nacional de Colombia · 2026-II**  
Entrega Final | Corte de datos: 14 de diciembre de 2026 | Periodo propuesto: 2020–2026 (parcial)


## 1. Pregunta de investigación e Hipótesis 
### Pregunta de investigación: 
¿Cómo difiere el precio de adjudicación relativo al precio base entre el sobre cerrado y la subasta ascendente en las enajenaciones del SECOP II, 2020–2026, según la naturaleza económica del bien? 
### Hipótesis: 
Con exploración de viabilidad se estima, Equivalencia del ingreso esperado en los formatos estándar con valores privados independientes, simetría, neutralidad al riesgo, misma asignación y condición de pago del tipo más bajo. Aversión al riesgo e información interdependiente pueden generar diferencias bajo supuestos específicos. 

## Selección y limpieza de datos 
### Datos y trazabilidad

Fuente: SECOP II – Procesos de Contratación, https://www.datos.gov.co/d/p6dx-8zbt. API: https://www.datos.gov.co/resource/p6dx-8zbt.json. Descarga: 7 de diciembre de 2026. Filtro de extracción: `upper(modalidad_de_contratacion) like '%ENAJEN%'`. Las modalidades observadas son enajenación con subasta y con sobre cerrado.

| Archivo | Filas | Descripción |
|---|---:|---|
| `M2_secop_original.csv` | 1430 | Copia histórica de la consulta |
| `M2_secop_limpio.csv` | 350 | Adjudicado y precios mayores que cero; añade cociente |
| `M2_revision_chatarra.csv` | 61 | Subconjunto V1.11191600 con columnas para revisión |

### Proceso de filtrado para el análisis
`M2_secop_limpio.csv` 
1. 350 => 326: Datos entre 2020 y 2026
2. 326 => 180: Más de un competidor registrado
3. 180 => 79: Revisión de los PDF de las adjudicaciones, que si tuvieran sentido, por ejemplo: concordaran las unidades. 

**Notas:** 
- Ya que solo se tomaron los precios de venta mayores al precio base puede haber un poco de sesgo de selección.
- Solo 8 de las ventas confirman por el documento pdf que efectivamente hubo más de un comprador, pero para lograr hacer la estimación se utiliza el criteriio de la base de datos.

### Variables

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

## Proceso Estadístico y Resultados

El análisis estadístico se ejecutó en cuatro etapas secuenciales para validar la integridad de la muestra, diagnosticar la distribución del recaudo relativo y contrastar los resultados empíricos frente a la teoría de subastas:

### 1. Verificación de Muestra y Estadísticas Preliminares (`05_verificar_M2.py`)
* **Métrica principal (`recaudo_relativo`):** Se evaluó la razón porcentual entre el valor total adjudicado y el precio base. Debido a valores atípicos extremos (p. ej., procesos de chatarrización con precios base simbólicos), las medias presentan alta dispersión (*9.542,83%* en sobre cerrado vs. *442,07%* en subasta), mientras que las medianas muestran un comportamiento estable cercano al precio de reserva (**100,82%** en sobre cerrado y **100,22%** en subasta).
* **Submuestra de chatarra (`V1.11191600`):** Se identificaron **61 procesos** en la categoría principal de chatarra (18 en *sobre cerrado* con mediana de **100,15%** y 43 en *subasta* con mediana de **102,61%**).

### 2. Diagnóstico, Sensibilidad y Cortes Temporales (`06_diagnostico_M2.py`)
* **Inspección de valores extremos:** Se aislaron los 5 valores más altos y más bajos de `recaudo_relativo` por modalidad para detectar anomalías de registro en SECOP (como procesos de chatarrización con precio base mínimo o enajenaciones de licores adjudicadas por debajo del precio base) y se exportó la submuestra de los **61 procesos** de chatarra para revisión manual.
* **Competencia (número de oferentes):** Se calculó la distribución de proveedores únicos por modalidad, observando una media de **3,07** oferentes en *sobre cerrado* (mediana: 2) frente a **2,21** en *subasta* (mediana: 2).
* **Análisis de sensibilidad (acotamiento exploratorio):** Para saber si un resultado se mantiene estable o si depende demasiado de un dato extremo o de una decisión arbitraria, se verifica la robustez de las medidas de tendencia central sin alterar la base definitiva, se evaluaron tres ventanas de `recaudo_relativo`:
  * **50% – 500%** ($n = 280$): media de *123,22%* (sobre cerrado) vs. *125,44%* (subasta); medianas de *101,90%* y *101,59%*.
  * **80% – 300%** ($n = 267$): media de *114,75%* vs. *119,54%*; medianas de *101,85%* y *101,59%*.
  * **100% – 200%** ($n = 241$): media de *110,21%* vs. *111,23%*; medianas de *101,86%* y *101,36%*.

Se concluye que para el conjunto de datos a mediana es el indicador más estable para describir el comportamiento típico de los procesos.
* **Delimitación temporal (2020–2026) y categorías comunes:** Se evaluó el subperiodo **2020–2026** ($n = 326$: 128 en *sobre cerrado* y 198 en *subasta*) y se identificaron las **26 categorías UNSPSC** presentes simultáneamente en ambas modalidades (que agrupan **255** procesos) para asegurar comparabilidad homogénea.

Cabe aclarar que las distintas etapas del embudo cumplen roles analíticos específicos y no se emplea una única muestra para todo el estudio. Se utiliza la base amplia del periodo (N = 326) para diagnosticar el nivel general de competencia en la plataforma (Sección 4, Figura 1); la muestra depurada principal (N = 79) para estimar las diferencias entre mecanismos bajo condiciones comparables (Figura 2); y los cortes intermedios o alternativos (N = 180 y N = 110) como pruebas de sensibilidad para verificar que los hallazgos no dependan arbitrariamente de los filtros aplicados (Sección 5).

### 3. Simulación Teórica de Subastas (`07_simulacion_teorica.py`)

Para evaluar si el comportamiento observado en SECOP responde a las reglas de cada modalidad o al nivel de competencia, se construyó un **punto de referencia teórico (benchmark)** mediante una **simulación Monte Carlo**:

* **¿Qué es y cómo funciona el proceso?**
  La simulación Monte Carlo consiste en repetir un experimento miles de veces utilizando valores aleatorios para estimar su resultado promedio esperado. En este script, se simularon miles de subastas sintéticas variando el número de participantes ($N$ desde **2 hasta 12 postores**), asignando a cada postor una valoración máxima aleatoria y evaluando dos mecanismos equivalentes a los del SECOP:
  1. **Primer precio (*Sobre cerrado*):** Cada participante presenta una oferta única sin conocer las demás, ajustando su puja por debajo de su valoración máxima; gana la oferta más alta y paga exactamente lo ofertado.
  2. **Segundo precio (*Subasta ascendente*):** Los participantes compiten hasta que solo queda un postor, quien gana pagando el valor de la segunda mejor oferta.

* **¿Por qué se utiliza frente a los datos de SECOP?**
  * **Validar la equivalencia entre modalidades:** Los resultados simulados convergen con la fórmula teórica $\frac{N-1}{N+1}$ (pasando de **33,33%** con 2 postores a **84,62%** con 12 postores) y arrojan valores prácticamente idénticos entre primer y segundo precio. Esto demuestra que, bajo condiciones estándar, **ninguna modalidad genera mayor recaudo por sí sola** si no cambia el número de oferentes.
  * **Cuantificar el impacto de la competencia:** La simulación evidencia que el principal motor del aumento en el precio de adjudicación es la **cantidad de postores**, no el formato de la subasta.
  * **Interpretar los hallazgos empíricos:** Al contrastar este marco teórico con los datos reales de SECOP —donde la mediana de participantes es de apenas **2 oferentes** y el recaudo mediano ronda el **100,2% – 100,8%** del precio base—, la simulación permite sustentar que los bajos márgenes sobre el precio inicial se explican por la **baja concurrencia de oferentes** (o precios base cercanos al valor comercial) y no por una ineficiencia propia del sobre cerrado frente a la subasta.

 ### 4. Consolidación de Resultados (`08_resumen.py`)
* Se generó la tabla resumen comparativa entre la **muestra histórica completa** ($n = 350$) y el **periodo propuesto 2020–2026** ($n = 326$), confirmando que el recaudo relativo mediano se mantiene prácticamente invariante entre modalidades y periodos (**100,82%** vs. **100,22%** en la muestra histórica; **100,51%** vs. **100,14%** en 2020–2026), mientras que la diferencia en las medias responde a la asimetría de la cola derecha en sobre cerrado.
 
 ## Organización

```text
├── README.md
├── requirements.txt
├── ejecutar_M2.py
├── datos/           # CSV históricos y diccionario
├── scripts/         # descarga, diagnóstico, simulación y validación
├── figuras/         # gráfica teórica reproducible
├── resultados/      # tablas y registro de ejecución
└── documentos/      # resumen ejecutivo y ruta de trabajo
```

## Referencias y transparencia académica

- Colombia Compra Eficiente. SECOP II – Procesos de Contratación. [Datos abiertos](https://www.datos.gov.co/d/p6dx-8zbt).
- Decreto 1082 de 2015, sección de enajenación de bienes del Estado; verificar reglas aplicables a cada procedimiento.
- Jehle, G. A. y Reny, P. J. (2011). *Advanced Microeconomic Theory* (3.ª ed.). Pearson.
- Hernández Lasso, H. Material docente de Microeconomía II, semana 14 (2026-II): `01_subastas.py` y `03_secop_subasta_inversa.py`.

