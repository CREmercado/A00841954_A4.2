# 4.2 Ejercicio de programación 1

Colección de utilidades en Python para procesamiento de texto y análisis estadístico, desarrolladas como parte del ejercicio de la asignatura "Pruebas de software y aseguramiento de la calidad".

## Descripción

- `compute_statistics.py`: cálculo de estadísticas descriptivas (media, mediana, moda, desviación estándar y varianza) sobre conjuntos de datos numéricos.
- `convert_numbers.py`: conversión y normalización de números entre distintos formatos y bases.
- `word_count.py`: análisis y conteo de palabras en archivos de texto, con limpieza básica de puntuación.

## Requisitos

- Python 3.7+

# Notas Importantes

- En `compute_statistics.py` se calculan cinco medidas estadísticas descriptivas. En particular, para la desviación estándar se utiliza como base el cálculo de la varianza poblacional, mientras que para la varianza se emplea la varianza muestral. Esto se debe a que, en los **Test Cases**, los resultados esperados se ajustan a dichos cálculos (desviación estándar basada en varianza poblacional y varianza basada en varianza muestral).

  Sin embargo, el Dr. Gerardo compartió material durante la semana indicando: "Desviación estándar poblacional, varianza poblacional". No obstante, los **Test Cases** proporcionados en ese mismo material no seguían esta lógica, sino que correspondían a la desviación estándar basada en varianza poblacional y a la varianza basada en varianza muestral.

  Por lo tanto, para garantizar la compatibilidad entre los resultados obtenidos en este trabajo y los valores esperados en los **Test Cases**, **se optó por implementar la desviación estándar basada en varianza poblacional y la varianza basada en varianza muestral**.

- En `compute_statistics.py` se usa `float` para el tratamiento numérico. Las salidas se formatean mostrando hasta los 15 primeros dígitos significativos cuando aplica (esto facilita la comparación con los ejemplos de los test cases y con exportes desde hojas de cálculo Excel).

- En `tests/P2` se detectó que el primer caso (`TC1`) de prueba original contenía dos entradas concatenadas en la misma columna. Para mantener la trazabilidad se separó ese caso en dos pruebas distintas y se alojaron como `tests/P2/TC0.txt` y `tests/P2/TC1.txt` según la reorganización aplicada.

## Uso

### Ejercicio 1. Compute statistics
```bash
python source/compute_statistics.py <archivo_datos>
```

### Ejercicio 2. Converter
```bash
python source/convert_numbers.py <archivo_datos>
```

### Ejercicio 3. Count Words
```bash
python source/word_count.py <archivo_datos>
```

## Estructura del Proyecto

```
├── source/                                # Código fuente de los ejercicios
│   ├── compute_statistics.py              # Ejercicio 1: Compute Statistics
│   ├── convert_numbers.py                 # Ejercicio 2: Number Converter
│   └── word_count.py                      # Ejercicio 3: Word Count
│
├── tests/                                 # Casos de prueba organizados por ejercicio
│   ├── P1/                                # Casos de prueba para Compute Statistics
│   ├── P2/                                # Casos de prueba para Number Converter
│   └── P3/                                # Casos de prueba para Word Count
│
├── results/                               # Resultados generados durante la ejecución
│   │
│   ├── console/                           # Registros de salida en consola
│   │   ├── compute_statistics/
│   │   │   ├── screenshots/               # Capturas de pantalla de ejecución
│   │   │   └── output.txt                 # Salida completa de consola
│   │   │
│   │   ├── convert_numbers/
│   │   │   ├── screenshots/
│   │   │   └── output.txt
│   │   │
│   │   └── word_count/
│   │       ├── screenshots/
│   │       └── output.txt
│   │
│   ├── pylint_reports/                    # Reportes de cumplimiento PEP8 usando pylint
│   │   ├── compute_statistics_pylint_report.txt
│   │   ├── convert_numbers_pylint_report.txt
│   │   └── word_count_pylint_report.txt
│   │
│   ├── StatisticsResults.txt              # Resultados completos del Ejercicio 1
│   ├── ConvertionResults.txt              # Resultados completos del Ejercicio 2
│   └── WordCountResults.txt               # Resultados completos del Ejercicio 3
│
└── README.txt                             # Documentación del proyecto
```

## Calidad de Código

Todos los módulos han sido analizados con PyLint. Los reportes se encuentran en `results/pylint_reports/`.

## Resultados y registros

- Resultados agregados:
  - `results/StatisticsResults.txt` (Ejercicio 1. Compute statistics)
  - `results/ConvertionResults.txt` (Ejercicio 2. Converter)
  - `results/WordCountResults.txt` (Ejercicio 3. Count Words)

- Salidas de consola y screenshots de contola en `results/console/` por cada ejercicio.
- Reportes de lint en `results/pylint_reports/`.

## Comandos útiles

### Ejercicio 1. Compute statistics

#### pylint
```bash
pylint source/compute_statistics.py --output-format=text > results/pylint_reports/compute_statistics_pylint_report.txt
```

#### Test Cases
```bash
python source/compute_statistics.py tests/P1/TC1.txt
python source/compute_statistics.py tests/P1/TC2.txt
python source/compute_statistics.py tests/P1/TC3.txt
python source/compute_statistics.py tests/P1/TC4.txt
python source/compute_statistics.py tests/P1/TC5.txt
python source/compute_statistics.py tests/P1/TC6.txt
python source/compute_statistics.py tests/P1/TC7.txt
```

### Ejercicio 2. Converter

#### pylint
```bash
pylint source/convert_numbers.py --output-format=text > results/pylint_reports/convert_numbers_pylint_report.txt
```

#### Test Cases
```bash
python source/convert_numbers.py tests/P2/TC0.txt
python source/convert_numbers.py tests/P2/TC1.txt
python source/convert_numbers.py tests/P2/TC2.txt
python source/convert_numbers.py tests/P2/TC3.txt
python source/convert_numbers.py tests/P2/TC4.txt
```

### Ejercicio 3. Count Words

#### pylint
```bash
pylint source/word_count.py --output-format=text > results/pylint_reports/word_count_pylint_report.txt
```

#### Test Cases
```bash
python source/word_count.py tests/P3/TC1.txt
python source/word_count.py tests/P3/TC2.txt
python source/word_count.py tests/P3/TC3.txt
python source/word_count.py tests/P3/TC4.txt
python source/word_count.py tests/P3/TC5.txt
```
