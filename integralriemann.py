#!/usr/bin/env python3
import math

print("\033[95mRealizado por: Elia Alfonzo. C.I: 32.495.353. Sección: 0520.\033[0m")
print("\033[95mAsignatura: Cálculo Numérico I | 230-3154\033[0m")

def integral_riemann(f, a, b, n):
    """
    Método de Integración Numérica por Sumas de Riemann.

    Este método aproxima el valor de una integral definida utilizando
    la expresión matemática:

        ∫[a,b] f(x) dx ≈ Σ f(x_i) · Δx

    donde:
        Δx = (b - a) / n
        x_i = a + i · Δx

    Cada término f(x_i) · Δx representa el área de un rectángulo,
    y la suma de estas áreas proporciona una aproximación del
    área total bajo la curva en el intervalo [a, b].

    Args:
        f (function): función a integrar.
        a (float): límite inferior de integración.
        b (float): límite superior de integración.
        n (int): número de subintervalos.

    Returns:
        float: valor aproximado de la integral definida.
    """

    dx = (b - a) / n     # Ancho de cada subintervalo (Δx)
    suma = 0.0

    for i in range(n):
        x = a + i * dx   # x_i = punto izquierdo del subintervalo
        suma += f(x)     # Σ f(x_i)

    integral = suma * dx # Σ f(x_i) · Δx → área aproximada
    return integral


if __name__ == "__main__":

    # -- PRUEBA DEL MÉTODO --
    # f(x) = x · √(1 + 2x²)
    # Intervalo: [0, 1]
    # Número de subintervalos: 1000

    f = lambda x: x * math.sqrt(1 + 2 * x**2)
    a = 0.0
    b = 1.0
    n = 1000

    # Integral aproximada por Riemann
    integral_aprox = integral_riemann(f, a, b, n)

    # Valor real de la integral:
    # (1/6)[(1 + 2x²)^(3/2)] evaluada en [0, 1]
    valor_real = (1 / 6) * ((1 + 2 * b**2)**(3/2) - (1 + 2 * a**2)**(3/2))

    # Error relativo
    error_relativo = abs((valor_real - integral_aprox) / valor_real)

    # Mostrar resultados
    print("\nMétodo de Integración Numérica (Riemann)")
    print("--------------------------------------")
    print(f"Integral aproximada: {integral_aprox:.6f}")
    print(f"Valor real:          {valor_real:.6f}")
    print(f"Error relativo:      {error_relativo:.6f}")