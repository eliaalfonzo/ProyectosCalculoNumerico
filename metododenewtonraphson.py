#!/usr/bin/env python3
import math

print("\033[95mRealizado por: Elia Alfonzo. C.I: 32.495.353. Sección: 0520.\033[0m")
print("\033[95mAsignatura: Cálculo Numérico I | 230-3154\033[0m")

def newton_raphson(f, df, x0, er):
    """Algoritmo de Newton-Raphson.

    Args:
        f (function): función a la que se desea calcular la raíz.
        df (function): derivada de la función f(x).
        x0 (float): valor inicial (aproximación inicial de la raíz).
        er (float): cota máxima del error permitido.

    Returns:
        tuple: retorna la raíz aproximada, el error final
               y la tabla de iteraciones del método.
    """
    ei = 1.0                  # Error inicial
    x_anterior = x0
    i = 0                     # Contador de iteraciones
    tabla = []                # Tabla de resultados

    while ei > er:
        # Fórmula iterativa de Newton-Raphson
        x_actual = x_anterior - f(x_anterior) / df(x_anterior)

        # Cálculo del error relativo
        ei = abs((x_actual - x_anterior) / x_actual)

        # Guardar fila en la tabla
        tabla.append((i, x_anterior, x_actual, ei))

        # Preparar siguiente iteración
        x_anterior = x_actual
        i += 1

    return x_actual, ei, tabla


if __name__ == "__main__":
    # Definición de la función
    # f(x) = sen(x) − e^(−x)
    f = lambda x: math.sin(x) - math.exp(-x)

    # Derivada de la función
    # f'(x) = cos(x) + e^(−x)
    df = lambda x: math.cos(x) + math.exp(-x)

    # Punto inicial
    x0 = 0.5

    # Error máximo permitido
    er = 0.03

    raiz, error, tabla = newton_raphson(f, df, x0, er)

    # Mostrar tabla de iteraciones
    print("\nTabla de iteraciones (Newton-Raphson)")
    print("i\tXi\t\tXi+1\t\tError")
    print("-" * 50)

    for fila in tabla:
        i, xi, xi1, ei = fila
        print(f"{i}\t{xi:.6f}\t{xi1:.6f}\t{ei:.6f}")

    # Mostrar resultados finales
    print("\nMétodo de Newton-Raphson")
    print("------------------------")
    print(f"Raíz aproximada: {raiz:.6f}")
    print(f"Error final: {error:.6f}")