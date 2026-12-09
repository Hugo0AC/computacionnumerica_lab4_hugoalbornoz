#Peak de crecida (Vandermonde y Lagrange)
from obtener_datos import datos_caudal

def obtener_nodos(nodos_especificos):
    datos = datos_caudal()[1:]
    nodos = []
    for dato in datos:
        if dato[0] in nodos_especificos:
            nodos.append([int(dato[1]), float(dato[2])])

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

def p2_main():
    nodos_especificos = ["22 jun", "23 jun", "24 jun", "25 jun"]
    nodos = obtener_nodos(nodos_especificos)
    #1. Matriz vandermonde
    vandermonde = resolver_vandermonde(nodos)
    print(vandermonde)
    #2. Verificar ambas formas con t=2.5
    resul_vandermonde = evaluar_vandermonde(nodos)
    resul_lagrange = evaluar_lagrange(nodos)
    print(resul_vandermonde)
    print(resul_lagrange)
