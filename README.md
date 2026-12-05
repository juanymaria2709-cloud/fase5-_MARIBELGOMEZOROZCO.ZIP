# FASE 5 – EVALUACIÓN FINAL POA
## Herramienta para evaluar el nivel de compromiso de cada sesión

### 1. Información del proyecto

- **Estudiante:** Maribel Gomez Orozco
- **Programa académico:** Ingeniería de Sistemas
- **Curso:** Fundamentos de Programación
- **Grupo:** 213022
- **Universidad:** Universidad Nacional Abierta y a Distancia – UNAD
- **Código fuente:** Autoría propia.

### 2. Descripción del proyecto

Este proyecto consiste en desarrollar una herramienta básica de programación en Python que permite evaluar el nivel de compromiso de los clientes durante sus sesiones.

El programa analiza dos datos principales: la duración de cada sesión, expresada en segundos, y el número de clics realizados por cada cliente.

A partir de esta información, el sistema determina el nivel de compromiso y lo clasifica en tres categorías: Alto, Medio o Bajo.

### 3. Objetivo general

Desarrollar un programa en Python que permita evaluar y clasificar el nivel de compromiso de cada cliente mediante el análisis de la duración de sus sesiones y el número de clics realizados.

### 4. Requerimientos del programa

El programa utiliza una matriz con cinco registros de clientes y aplica una función para determinar su clasificación.

**Datos de entrada:**

- Identificación del cliente.
- Duración de la sesión en segundos.
- Número de clics realizados.

**Procesamiento:**

Se utiliza una función llamada `clasificar_compromiso()` que evalúa las condiciones establecidas mediante estructuras condicionales.

**Datos de salida:**

Un informe que muestra el ID del cliente, la duración de la sesión, el número de clics y su nivel de compromiso.

### 5. Reglas de clasificación

El programa utiliza las siguientes condiciones:

| Clasificación | Condición |
|---|---|
| Alto | Duración mayor a 180 segundos y más de 8 clics. |
| Bajo | Duración menor a 60 segundos o menos de 3 clics. |
| Medio | Cualquier otro resultado. |

### 6. Datos utilizados

El programa trabaja con cinco sesiones de ejemplo:

| Cliente | Duración | Clics |
|---|---:|---:|
| C001 | 210 | 10 |
| C002 | 45 | 2 |
| C003 | 120 | 5 |
| C004 | 200 | 9 |
| C005 | 30 | 1 |

### 7. Herramientas y conceptos utilizados

- Lenguaje de programación Python.
- Matrices y listas.
- Funciones.
- Estructuras condicionales (`if`, `elif`, `else`).
- Ciclos (`for`).
- Operadores lógicos (`and`, `or`).
- Pruebas de verificación mediante `assert`.

### 8. Resultados esperados

Al ejecutar el programa se obtiene la siguiente clasificación:

- **Alto:** 2 clientes.
- **Medio:** 1 cliente.
- **Bajo:** 2 clientes.

El programa también realiza diez pruebas de verificación para comprobar que las condiciones de clasificación funcionen correctamente.

### 9. Cómo ejecutar el programa

1. Descargar el archivo de Python desde este repositorio.
2. Abrirlo utilizando Python, Visual Studio Code o Google Colab.
3. Ejecutar el programa.
4. Observar el informe de compromiso de los clientes.
5. Verificar que las pruebas finalicen correctamente con el mensaje: `TODAS LAS PRUEBAS FUERON APROBADAS`.

### 10. Conclusión

El desarrollo de este proyecto permitió aplicar conocimientos básicos de programación en Python, utilizando matrices, funciones, ciclos y estructuras condicionales.

La herramienta permite analizar los datos de cada sesión y obtener una clasificación del nivel de compromiso de los clientes de manera sencilla y organizada.

### 11. Autoría

**Maribel Gomez Orozco**

Estudiante de Ingeniería de Sistemas.

Universidad Nacional Abierta y a Distancia – UNAD.

Grupo 213022.

Proyecto desarrollado como parte de la actividad Fase 5 – Evaluación Final POA.
