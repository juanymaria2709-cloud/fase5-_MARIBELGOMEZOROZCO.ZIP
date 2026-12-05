# Fase 5 - Evaluación del Compromiso de cada Sesión

Proyecto desarrollado en Python para la **Fase 5** del curso **Fundamentos de Programación** (213022).

## Descripción
Este programa procesa una lista de sesiones de clientes (`ID cliente`, `duración` en segundos y `número de clics`) y clasifica el nivel de compromiso de cada sesión mostrando un informe formateado en consola.

## Contenido del repositorio
* `FASE 5_MARIBEL GOMEZ.py`: Código fuente con la función `clasificar_compromiso()` y la generación del reporte en consola.

## Ejecución
1. Tener instalado **Python 3**.
2. Ejecutar el archivo desde la terminal o Visual Studio Code:
   ```bash
   python "FASE 5_MARIBEL GOMEZ.py"
   ## Pruebas de Escritorio y Ejecución

### Datos de entrada

| ID Cliente | Duración (s) | Número de Clics |
| :--- | :---: | :---: |
| C001 | 210 | 10 |
| C002 | 45 | 2 |
| C003 | 120 | 5 |
| C004 | 200 | 9 |
| C005 | 30 | 1 |

### Salida esperada en consola
```text
INFORME DE COMPROMISO DE CLIENTES POR SESIÓN
========================================================
ID Cliente      | Duración (s)   | Clics    | Compromiso
--------------------------------------------------------
C001            | 210            | 10       | Alto
C002            | 45             | 2        | Bajo
C003            | 120            | 5        | Medio
C004            | 200            | 9        | Alto
C005            | 30             | 1        | Bajo
========================================================
```

## Autor
* **Maribel Gómez Orozco**
*
