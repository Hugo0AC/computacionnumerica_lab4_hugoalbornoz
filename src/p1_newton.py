#Recuperar el dato perdido (Interpolacion de Newton)
from obtener_datos import datos_lluvia

def obtencion_nodods(nodos_especificos):
    datos = datos_lluvia()[1:]
    p = [] #Lluvia acumulada
    t = [] #Horas transcurridas
    for dato in datos:
        if int(dato[0]) in nodos_especificos:
            t.append(float(dato[0]))
            p.append(float(dato[1]))

    return t, p

def diferencias_divididas(t, p):
    n = len(t)
    d = []
    for _ in range(n):
        fila = []
        for _ in range(n):
            fila.append(0.0)
        d.append(fila)

    for i in range(n):
        d[i][0] = p[i]

    for j in range(1, n):
        for i in range(n - j):
            numerador = d[i + 1][j - 1] - d[i][j - 1]
            denominador = t[i + j] - t[i]
            d[i][j] = numerador / denominador

    return d

def p1_main():
    #1. Tabla diferencias divididas
    nodos_especificos = [39, 42, 45, 51, 54]
    t, p = obtencion_nodods(nodos_especificos)
    d = diferencias_divididas(t, p)
    for linea in d:
        print(linea)