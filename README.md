# FASE 5 – EVALUACIÓN FINAL POA

## Herramienta para evaluar el nivel de compromiso de cada sesión

### 1. Información del proyecto

- **Estudiante:** Maribel Gomez Orozco
- **Programa académico:** Ingeniería de Sistemas
- **Curso:** Fundamentos de Programación
- **Grupo:** 213022 A 2204
- **Universidad:** Universidad Nacional Abierta y a Distancia – UNAD
- **Código fuente:** Autoría propia.

### 2. Descripción del proyecto

Este proyecto consiste en desarrollar una herramienta básica de programación en Python que permite evaluar el nivel de compromiso de los clientes durante sus sesiones.

A partir de esta información, el sistema determina el nivel de compromiso y lo clasifica en tres categorías: Alto, Medio o Bajo.

### 3. Objetivo general

Desarrollar un programa en Python que permita evaluar y clasificar el nivel de compromiso de cada cliente mediante el análisis de la duración de sus sesiones y el número de clics realizados.

### 4. Requerimientos del programa

El programa utiliza una matriz con cinco registros de clientes y aplica una función para determinar su clasificación.

**Datos de entrada:**
- Identificación del cliente.
- Duración de la sesión en segundos.
- Número de clics realizados.

**Datos de salida:**

Un informe que muestra el ID del cliente, la duración de la sesión, el número de clics y su nivel de compromiso.

### 5. Reglas de clasificación

| Clasificación | Condición |
|---|---|
| Alto | Duración mayor a 180 segundos y más de 8 clics. |
| Bajo | Duración menor a 60 segundos o menos de 3 clics. |
| Medio | Cualquier otro resultado. |

### 6. Datos utilizados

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

- **Alto:** 2 clientes.
- **Medio:** 1 cliente.
- **Bajo:** 2 clientes.

El programa realiza diez pruebas de verificación para comprobar que las condiciones de clasificación funcionen correctamente.

### 11. Autoría

**Maribel Gomez Orozco**

Estudiante de Ingeniería de Sistemas.

Universidad Nacional Abierta y a Distancia – UNAD.

Grupo 213022.

Proyecto desarrollado como parte de la actividad Fase 5 – Evaluación Final POA.
