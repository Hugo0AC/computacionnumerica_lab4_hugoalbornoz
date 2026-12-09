#Peak de crecida (Vandermonde y Lagrange)
import os
from obtener_datos import datos_caudal

def obtener_nodos(nodos_especificos):
    datos = datos_caudal()[1:]
    nodos = []
    for dato in datos:
        if dato[0] in nodos_especificos:
            nodos.append([float(dato[1]), float(dato[2])])

    return nodos

def resolver_vandermonde(nodos):
    n = len(nodos)
    matriz = []
    for i in range(n):
        t = nodos[i][0]
        q = nodos[i][1]
        fila = [t ** (n - 1 - k) for k in range(n)] + [q]
        matriz.append(fila)

    for i in range(n):
        if matriz[i][i] == 0:
            for fila in range(i + 1, n):
                if matriz[fila][i] != 0:
                    matriz[i], matriz[fila] = matriz[fila], matriz[i]
                    break

        pivote = matriz[i][i]
        for k in range(i, n + 1):
            matriz[i][k] /= pivote

        for fila in range(n):
            if fila != i:
                factor = matriz[fila][i]
                for k in range(i, n + 1):
                    matriz[fila][k] -= factor * matriz[i][k]

    return [matriz[i][n] for i in range(n)]

def evaluar_lagrange(nodos):
    t = 2.5
    n = len(nodos)
    resultado = 0.0

    for i in range(n):
        ti = nodos[i][0]
        qi = nodos[i][1]

        # Calcular L_i(t)
        li = 1.0
        for j in range(n):
            if j != i:
                tj = nodos[j][0]
                li *= (t - tj) / (ti - tj)

        resultado += qi * li

    return resultado

def evaluar_vandermonde(coeficientes, t=2.5):
    n = len(coeficientes)
    resultado = 0.0
    for i in range(n):
        resultado += coeficientes[i] * (t ** (n - 1 - i))
    return resultado

def obtener_peak(coeficientes):
    a, b, c = coeficientes[:3]

    if len(coeficientes) == 4:
        A = 3 * a
        B = 2 * b
        C = c

        discriminante = B**2 - 4*A*C
        raices = [
            (-B + discriminante**0.5) / (2*A),
            (-B - discriminante**0.5) / (2*A)
        ]

        t_peak = max(raices)

    else:
        t_peak = -b / (2*a)

    q_peak = evaluar_vandermonde(coeficientes, t_peak)

    return t_peak, q_peak

def p2_main():
    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", "Respuesta_p2.md"), "w") as archivo:
        print("# Respuesta Problema 2 - Peak de crecida (Vandermonde y Lagrange)", file=archivo)

        nodos_especificos = ["22 jun", "23 jun", "24 jun", "25 jun"]
        nodos = obtener_nodos(nodos_especificos)
        #1. Matriz vandermonde
        vandermonde = resolver_vandermonde(nodos)
        print("\n## 1. Coeficientes del polinomio (metodo de Vandermonde, grado 3)\n", file=archivo)
        print("Nodos utilizados: 22 jun, 23 jun, 24 jun, 25 jun\n", file=archivo)
        print("| Termino | Coeficiente |\n|---|---|", file=archivo)
        for i, coef in enumerate(vandermonde):
            print(f"| t^{len(vandermonde) - 1 - i} | {coef} |", file=archivo)
        #2. Verificar ambas formas con t=2.5
        resul_vandermonde = evaluar_vandermonde(vandermonde)
        resul_lagrange = evaluar_lagrange(nodos)
        print("\n## 2. Verificacion en t = 2.5\n", file=archivo)
        print(f"| Metodo | Resultado |\n"
            f"|---|---|\n"
            f"| Vandermonde | {resul_vandermonde} |\n"
            f"| Lagrange | {resul_lagrange} |", file=archivo)
        #3. PEak
        t_peak, q_peak = obtener_peak(vandermonde)
        print("\n## 3. Peak de crecida con polinomio de grado 3\n", file=archivo)
        print(f"- **Peak grado 3:** {t_peak:.5f} dias, {q_peak:.2f} m3/s", file=archivo)

        #punto 4
        nodos2 = obtener_nodos(["23 jun", "24 jun", "25 jun"])
        vandermonde2 = resolver_vandermonde(nodos2)

        t_peak2, q_peak2 = obtener_peak(vandermonde2)

        print("\n## 4. Peak de crecida con polinomio de grado 2\n", file=archivo)
        print("Nodos utilizados: 23 jun, 24 jun, 25 jun\n", file=archivo)
        print(f"- **Peak grado 2:** {t_peak2:.5f} dias, {q_peak2:.2f} m3/s", file=archivo)

p2_main()