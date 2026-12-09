#Recuperar el dato perdido (Interpolacion de Newton)
import os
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

def estimacion_error(t, p, x):
    d = diferencias_divididas(t, p)

    # Diferencia dividida de orden 5
    diferencia_orden5 = d[0][5]

    # Producto (x-x0)(x-x1)...(x-x4)
    producto = 1.0

    for i in range(len(t) - 1):
        producto *= (x - t[i])

    error = diferencia_orden5 * producto

    return error

def newton_adelante(t, p, x):
    d = diferencias_divididas(t, p)

    resultado = d[0][0]
    producto = 1.0

    for j in range(1, len(t)):
        producto *= (x - t[j-1])
        resultado += d[0][j] * producto

    return resultado

def newton_atras(t, p, x):
    t = t[::-1]
    p = p[::-1]

    d = diferencias_divididas(t, p)

    resultado = d[0][0]
    producto = 1.0

    for j in range(1, len(t)):
        producto *= (x - t[j-1])
        resultado += d[0][j] * producto

    return resultado

def calcular_errores(valor_estimado, error_estimado):
    valor_real = 82.4

    error_absoluto = abs(valor_real - valor_estimado)
    error_relativo = error_absoluto / abs(valor_real)
    error_real_signo = valor_real - valor_estimado

    return error_absoluto, error_relativo, error_real_signo, error_estimado

def p1_main():
    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", "Respuesta_p1.md"), "w") as archivo:
        print("# Respuesta Problema 1 - Recuperar el dato perdido (Interpolacion de Newton)", file=archivo)

        #1. Tabla diferencias divididas
        print("\n## 1. Tabla de diferencias divididas\n", file=archivo)
        print("Nodos utilizados (horas): 39, 42, 45, 51, 54\n", file=archivo)
        nodos_especificos = [39, 42, 45, 51, 54]
        t, p = obtencion_nodods(nodos_especificos)
        d = diferencias_divididas(t, p)
        print("| Nodo | t (horas) | " + " | ".join(f"Orden {k}" for k in range(len(d))) + " |", file=archivo)
        print("|" + "---|" * (len(d) + 2), file=archivo)
        for i, linea in enumerate(d):
            print(f"| {i + 1} | {t[i]} | " + " | ".join(str(valor) for valor in linea) + " |", file=archivo)

        adelante = newton_adelante(t, p, 48)
        atras = newton_atras(t, p, 48)

        print("\n## 2. Interpolacion de Newton en x = 48 horas\n", file=archivo)
        print(f"- **Newton hacia adelante:** {adelante}\n- **Newton hacia atras:** {atras}\n- **Diferencia (adelante - atras):** {(adelante - atras)}", file=archivo)

        nodos_error = [39, 42, 45, 51, 54, 57]
        t2, p2 = obtencion_nodods(nodos_error)
        error = estimacion_error(t2, p2, 48)
        print("\n## 3. Estimacion del error\n", file=archivo)
        print("Nodos utilizados (horas): 39, 42, 45, 51, 54, 57\n", file=archivo)
        print(f"- **Error estimado (diferencia dividida de orden 5 por producto):** {error}", file=archivo)

        ea, er, er_signo, ee = calcular_errores(atras, error)
        print("\n## 4. Analisis de errores\n", file=archivo)
        print("Se utiliza el valor obtenido con Newton hacia atras.\n", file=archivo)
        print(f"| Medida | Valor |\n"
            f"|---|---|\n"
            f"| Error absoluto | {ea:.4f} mm |\n"
            f"| Error relativo | {er:.6f} |\n"
            f"| Error relativo porcentual | {er * 100:.4f}% |\n"
            f"| Error real con signo | {er_signo:.4f} mm |\n"
            f"| Error estimado | {ee:.4f} mm |", file=archivo)

p1_main()