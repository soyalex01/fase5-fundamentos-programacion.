# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Alex Garzón
Problema 1: Clasificación del nivel de compromiso de sesiones de clientes

Cada fila de la matriz tiene el formato:
[ID del cliente, Duración de la sesión (segundos), Número de clics]
"""

# ---------------------------------------------------------------
# Constantes: umbrales de la lógica de negocio
# ---------------------------------------------------------------
DURACION_ALTA = 180   # Alto: duración mayor a 180 s
CLICS_ALTOS = 8       # Alto: más de 8 clics
DURACION_BAJA = 60    # Bajo: duración menor a 60 s
CLICS_BAJOS = 3       # Bajo: menos de 3 clics

# ---------------------------------------------------------------
# Datos iniciales: matriz de sesiones (mínimo 5, aquí 7)
# ---------------------------------------------------------------
sesiones = [
    ["C001", 240, 12],   # Alto: cumple ambas condiciones
    ["C002", 45, 10],    # Bajo: dura menos de 60 s
    ["C003", 150, 5],    # Medio: no cumple Alto ni Bajo
    ["C004", 300, 2],    # Bajo: menos de 3 clics
    ["C005", 200, 8],    # Medio: límite, 8 clics no es más de 8
    ["C006", 180, 15],   # Medio: límite, 180 s no es más de 180
    ["C007", 420, 20],   # Alto: cumple ambas condiciones
]


def clasificar_compromiso(duracion, clics):
    """Retorna 'Alto', 'Medio' o 'Bajo' según la duración y los clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        clasificacion = "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        clasificacion = "Bajo"
    else:
        clasificacion = "Medio"
    return clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz e imprime el ID de cada cliente con su clasificación."""
    contador_alto = 0
    contador_medio = 0
    contador_bajo = 0

    print("=" * 50)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 50)
    print(f"{'ID Cliente':<12}{'Duración (s)':>14}{'Clics':>8}{'Nivel':>12}")
    print("-" * 50)

    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        nivel = clasificar_compromiso(duracion, clics)

        if nivel == "Alto":
            contador_alto += 1
        elif nivel == "Medio":
            contador_medio += 1
        else:
            contador_bajo += 1

        print(f"{id_cliente:<12}{duracion:>14}{clics:>8}{nivel:>12}")

    print("-" * 50)
    print(f"Total de sesiones evaluadas: {len(matriz)}")
    print(f"  Alto : {contador_alto}")
    print(f"  Medio: {contador_medio}")
    print(f"  Bajo : {contador_bajo}")
    print("=" * 50)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(sesiones)