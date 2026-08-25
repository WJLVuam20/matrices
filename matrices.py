# Programa para resolver sistemas de ecuaciones
# usando eliminación por filas


def mostrar_matriz(matriz):
    for fila in matriz:
        print("[", end=" ")

        for numero in fila:
            if abs(numero) < 0.000001:
                numero = 0

            print(f"{numero:7.2f}", end=" ")

        print("]")
    print()


def intercambiar_filas(matriz, fila1, fila2):
    temporal = matriz[fila1]
    matriz[fila1] = matriz[fila2]
    matriz[fila2] = temporal


def eliminar_filas(matriz):

    filas = len(matriz)
    columnas = len(matriz[0])

    pivote = 0

    for columna in range(columnas - 1):

        # Buscar una fila con un valor diferente de cero
        fila_pivote = pivote

        while fila_pivote < filas and matriz[fila_pivote][columna] == 0:
            fila_pivote += 1

        if fila_pivote == filas:
            continue

        # Intercambiar filas si es necesario
        if fila_pivote != pivote:

            print("Movimiento:")
            print(f"F{pivote + 1} <-> F{fila_pivote + 1}")

            intercambiar_filas(matriz, pivote, fila_pivote)

            mostrar_matriz(matriz)

        # Hacer ceros debajo del pivote
        for fila in range(pivote + 1, filas):

            if matriz[fila][columna] != 0:

                factor = (
                    matriz[fila][columna]
                    / matriz[pivote][columna]
                )

                print("Movimiento:")

                if factor > 0:
                    print(
                        f"F{fila + 1} -> "
                        f"F{fila + 1} - {factor:.2f}F{pivote + 1}"
                    )
                else:
                    print(
                        f"F{fila + 1} -> "
                        f"F{fila + 1} + {abs(factor):.2f}F{pivote + 1}"
                    )

                # Realizar la operación
                for j in range(columnas):
                    matriz[fila][j] -= (
                        factor * matriz[pivote][j]
                    )

                mostrar_matriz(matriz)

        pivote += 1

        if pivote == filas:
            break


def obtener_solucion(matriz):

    filas = len(matriz)
    variables = len(matriz[0]) - 1

    solucion = [0] * variables

    # Sustitución hacia atrás
    for i in range(filas - 1, -1, -1):

        columna_pivote = -1

        for j in range(variables):

            if abs(matriz[i][j]) > 0.000001:
                columna_pivote = j
                break

        if columna_pivote == -1:
            continue

        resultado = matriz[i][variables]

        for j in range(columna_pivote + 1, variables):

            resultado -= (
                matriz[i][j] * solucion[j]
            )

        solucion[columna_pivote] = (
            resultado / matriz[i][columna_pivote]
        )

    return solucion


def analizar_sistema(matriz):

    filas = len(matriz)
    variables = len(matriz[0]) - 1

    rango = 0

    for i in range(filas):

        tiene_coeficientes = False

        for j in range(variables):

            if abs(matriz[i][j]) > 0.000001:
                tiene_coeficientes = True
                break

        # Caso 0 = número diferente de cero
        if not tiene_coeficientes:

            if abs(matriz[i][variables]) > 0.000001:
                return "ninguna"

        if tiene_coeficientes:
            rango += 1

    if rango < variables:
        return "infinitas"

    return "unica"


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

print("==========================================")
print("    SISTEMA DE ECUACIONES LINEALES")
print("       ELIMINACION POR FILAS")
print("==========================================")
print()

filas = int(input("Cantidad de ecuaciones: "))
variables = int(input("Cantidad de incógnitas: "))

matriz = []

print()
print("Ingrese los coeficientes y el término")
print("independiente de cada ecuación.")
print()

for i in range(filas):

    while True:

        datos = input(
            f"Ecuación {i + 1}: "
        ).split()

        if len(datos) != variables + 1:

            print(
                f"Debe ingresar {variables + 1} valores."
            )

            continue

        fila = []

        for dato in datos:
            fila.append(float(dato))

        matriz.append(fila)

        break


# ------------------------------------------
# MATRIZ ORIGINAL
# ------------------------------------------

print()
print("==========================================")
print("             MATRIZ ORIGINAL")
print("==========================================")

mostrar_matriz(matriz)


# ------------------------------------------
# ELIMINACIÓN POR FILAS
# ------------------------------------------

print("==========================================")
print("       PASOS DE ELIMINACION POR FILAS")
print("==========================================")
print()

eliminar_filas(matriz)


# ------------------------------------------
# MATRIZ FINAL
# ------------------------------------------

print("==========================================")
print("          FORMA ESCALONADA FINAL")
print("==========================================")

mostrar_matriz(matriz)


# ------------------------------------------
# RESULTADO
# ------------------------------------------

tipo = analizar_sistema(matriz)

print("==========================================")
print("                 RESULTADO")
print("==========================================")

if tipo == "ninguna":

    print("El sistema no tiene solución.")

elif tipo == "infinitas":

    print("El sistema tiene infinitas soluciones.")

else:

    solucion = obtener_solucion(matriz)

    print("El sistema tiene una única solución.")
    print()

    for i in range(variables):

        print(
            f"x{i + 1} = {solucion[i]:.4f}"
        )