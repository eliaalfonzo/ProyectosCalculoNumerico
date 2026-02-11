#!/usr/bin/env python3
import math

print("\033[95mRealizado por: Elia Alfonzo. C.I: 32.495.353. Sección: 0520.\033[0m")
print("\033[95mAsignatura: Cálculo Numérico I | 230-3154\033[0m")

def biseccion(f, a, b, er, n):
    """Algoritmo de Bisección con tabla de iteraciones.

    Args:
        f (function): función a la que se le desea calcular la raíz.
        a (float): límite inferior del intervalo.
        b (float): límite superior del intervalo.
        er (float): error relativo permitido.
        n (int): número máximo de iteraciones.

    Returns:
        tuple: raíz aproximada, último error calculado.
    """

    ei = 1.0            # Error inicial
    i = 1               # Contador de iteraciones
    m_anterior = None   # Punto medio anterior

    # Tabla
    print("\nTabla del Método de Bisección")
    print("Iteración\tPunto Medio\t\tError")
    print("-----------------------------------------------")

    while (ei > er) and (i <= n):
        # Punto medio
        m_actual = (a + b) / 2

        # Cálculo del error relativo (desde la segunda iteración)
        if m_anterior is not None:
            ei = abs((m_actual - m_anterior) / m_actual)

        # Mostrar fila de la tabla
        print(f"{i}\t\t{m_actual:.6f}\t\t{ei:.6f}")

        # Criterio de selección del subintervalo
        if f(a) * f(m_actual) < 0:
            b = m_actual
        elif f(m_actual) * f(b) < 0:
            a = m_actual
        else:
            # Raíz exacta encontrada
            return m_actual, ei

        # Actualizar valores
        m_anterior = m_actual
        i += 1

    return m_actual, ei


if __name__ == "__main__":

    # -- PRUEBA DEL MÉTODO --
    # f(x) = sen(x) − e^(−x)
    # Intervalo: [0, 1]
    # Error permitido: 0.04
    # Máximo de iteraciones: 100

    f = lambda x: math.sin(x) - math.exp(-x)
    a = 0.0
    b = 1.0
    er = 0.04
    n = 100

    raiz, error = biseccion(f, a, b, er, n)

    # Resultados finales
    print("\nMétodo de Bisección")
    print("-------------------")
    print(f"Raíz aproximada: {raiz:.6f}")
    print(f"Error final:     {error:.6f}")