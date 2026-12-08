# Equivalencia de ingresos en la enajenación de bienes del Estado colombiano

**Proyecto M2 · Microeconomía II · Universidad Nacional de Colombia · 2026-II**  
Avance de investigación | Corte de datos: 7 de diciembre de 2026 | Periodo propuesto: 2020–2026 (parcial)

> **Estado:** exploración de viabilidad y diseño metodológico. No corresponde a la entrega final ni a un contraste causal del teorema.

## 1. Pregunta de investigación

¿Existen diferencias en el valor de adjudicación relativo al precio base entre las subastas y la venta por sobre cerrado de bienes estatales en Colombia, según los procesos publicados en SECOP II entre 2020 y 2026, considerando el tipo de bien, su valor base y la competencia registrada?

La predicción de referencia es la equivalencia del ingreso esperado en formatos ideales bajo valores privados independientes, simetría, neutralidad al riesgo y condiciones equivalentes de asignación y pago del tipo inferior. Las reglas colombianas no reproducen necesariamente estos mecanismos ideales. La aversión al riesgo y la información interdependiente pueden alterar la predicción bajo supuestos adicionales.

![Simulación de equivalencia de ingresos](figuras/equivalencia_teorica.png)

*Figura 1. Predicción teórica y simulaciones de primer y segundo precio. Valores privados uniformes entre 0 y 100; sin reserva. No son observaciones del SECOP II.*

## 2. Datos y resultados preliminares

Fuente: [SECOP II – Procesos de Contratación, Colombia Compra Eficiente](https://www.datos.gov.co/d/p6dx-8zbt). Descarga histórica conservada sin modificación.

| Selección histórica | Subasta | Sobre cerrado | Total |
|---|---:|---:|---:|
| Procesos originales | 809 | 621 | 1.430 |
| Precios positivos | 223 | 150 | 373 |
| Adjudicados y precios positivos | 212 | 138 | 350 |
| Categoría V1.11191600 (revisión) | 43 | 18 | 61 |

El indicador exploratorio es `100 × valor_total_adjudicacion / precio_base`. Las medianas de la muestra de 350 procesos son 100,22 % (subasta) y 100,82 % (sobre cerrado). Existen valores extremos y posibles diferencias de unidades entre campos; por ello, las medias brutas no permiten concluir qué mecanismo obtiene mayores ingresos. No se han verificado documentos de adjudicación individuales. El precio de adjudicación no equivale necesariamente a recaudo efectivo.

[Diccionario de datos y criterios](datos/README.md) · [Resumen ejecutivo de la jornada](documentos/Resumen_ejecutivo_M2_7_diciembre_2026.pdf) · [Ruta de investigación](documentos/Ruta_consolidada.md)

## 3. Metodología propuesta

1. Acordar pregunta, periodo y predicción teórica; documentar la exploración previa a la prueba definitiva.
2. Verificar la naturaleza de las ventas, las unidades de precio y los criterios de exclusión; registrar cada decisión.
3. Comparar categorías comunes y valores base comparables; distinguir procesos no adjudicados de desiertos confirmados.
4. Estimar diferencias descriptivas y ajustadas con intervalos de confianza; analizar la relación con la competencia registrada. Evaluar sensibilidad sin escoger filtros en función del resultado.
5. Contrastar con la teoría, discutir las reglas institucionales y los límites de identificación; preparar informe y defensa.

El número de proveedores únicos con respuestas es una aproximación, no necesariamente el número de postores habilitados. Un resultado no significativo no demuestra equivalencia, y una asociación no identifica causalidad.

## 4. Reproducción

Requisitos: Python 3.13 recomendado. Desde la raíz del repositorio, en Positron o una terminal de Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ejecutar_M2.py
```

En macOS/Linux: `python3 -m venv .venv`, `./.venv/bin/python -m pip install -r requirements.txt` y `./.venv/bin/python ejecutar_M2.py`.

La ejecución usa la copia histórica local sin Internet (la instalación de dependencias sí puede requerirlo). Regenera tablas, archivos intermedios y la figura teórica; valida los identificadores y cocientes históricos. No modifica los CSV de `datos/`.

Una consulta nueva es opcional: `python scripts/05_verificar_M2.py --descargar` y `python scripts/06_diagnostico_M2.py --actual`, usando el intérprete del entorno. Se guarda por separado en `resultados/consulta_actual/`; no se sustituye por datos simulados si falla. La consulta en vivo no se volvió a ejecutar al empaquetar este repositorio.

## 5. Organización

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

## 6. Referencias y transparencia académica

- Colombia Compra Eficiente. SECOP II – Procesos de Contratación. [Datos abiertos](https://www.datos.gov.co/d/p6dx-8zbt).
- Decreto 1082 de 2015, sección de enajenación de bienes del Estado; verificar reglas aplicables a cada procedimiento.
- Jehle, G. A. y Reny, P. J. (2011). *Advanced Microeconomic Theory* (3.ª ed.). Pearson.
- Hernández Lasso, H. Material docente de Microeconomía II, semana 14 (2026-II): `01_subastas.py` y `03_secop_subasta_inversa.py`. Consultar en el repositorio del curso. No se redistribuyen aquí los scripts originales del profesor sin autorización.

El proyecto utiliza ChatGPT como apoyo para programación, diagnóstico y documentación. Los integrantes deben revisar y comprender cada procedimiento. Los scripts 05 y 06 reconstruyen el trabajo exploratorio de la jornada; 07 y 08 se añadieron para esta versión reproducible. La gráfica teórica no constituye evidencia empírica.

**Integrantes:** completar los tres nombres antes de compartir con el docente.  
**Versión:** 0.1 — avance preliminar, 7 de diciembre de 2026.
