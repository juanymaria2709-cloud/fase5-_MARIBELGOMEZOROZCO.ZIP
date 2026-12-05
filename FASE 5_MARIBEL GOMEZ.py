"""# ==============================================================================
# FASE 5 - EVALUACIÓN FINAL POA
# Herramienta para evaluar el nivel de compromiso de cada sesión
# ==============================================================================
# Presentado por: Maribel Gomez Orozco
# Documento / CC1056868217
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación
# Grupo: 213022
# Código Fuente: Autoría propia
# ==============================================================================
"""

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Datos de prueba:
# (duracion, clics, resultado esperado)

pruebas = [
    (220, 12, "Alto"),
    (45, 5, "Bajo"),
    (120, 6, "Medio"),
    (200, 4, "Medio"),
    (50, 2, "Bajo"),
    (180, 9, "Medio"),
    (181, 8, "Medio"),
    (60, 3, "Medio"),
    (59, 8, "Bajo"),
    (100, 2, "Bajo")
]

print("VERIFICACION DEL PROGRAMA")
print("-------------------------")

for numero, prueba in enumerate(pruebas, start=1):

    duracion, clics, esperado = prueba

    obtenido = clasificar_compromiso(duracion, clics)

    print("Prueba:", numero)
    print("Resultado esperado:", esperado)
    print("Resultado obtenido:", obtenido)

    assert obtenido == esperado, "Error en la prueba"

    print("Estado: CORRECTO")
    print("-------------------------")

print("TODAS LAS PRUEBAS FUERON APROBADAS")
"""
## Pruebas de Escritorio y Ejecución
### Datos de entrada

| ID Cliente | Duración (s) | Número de Clics |
| :--- | :---: | :---: |
| C001 | 210 | 10 |
| C002 | 45 | 2 |
| C003 | 120 | 5 |
| C004 | 200 | 9 |
| C005 | 30 | 1 |
### Salida esperada en consola###
INFORME DE COMPROMISO DE CLIENTES POR SESIÓN
========================================================
ID Cliente      | Duración (s)   | Clics    | Compromiso
--------------------------------------------------------
C001            | 210            | 10       | Alto
C002            | 45             | 2        | Bajo
C003            | 120            | 5        | Medio
C004            | 200            | 9        | Alto
C005            | 30             | 1        | Bajo
=======================================================...),
"""
