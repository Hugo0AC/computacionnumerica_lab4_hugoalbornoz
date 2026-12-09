import os
from obtener_datos import datos_caudal

def trapecio(q, h):
    volumen = 0.0
    for i in range(0, len(q) - 1):
        volumen += (h / 2) * (q[i] + q[i + 1])
    return volumen

def simpson_un_tercio(q, h):
    volumen = 0.0
    for i in range(0, len(q) - 2, 2):
        volumen += (h / 3) * (q[i] + 4 * q[i + 1] + q[i + 2])
    return volumen


def simpson_tres_octavos(q, h):
    volumen = 0.0
    for i in range(0, len(q) - 3, 3):
        volumen += (3 * h / 8) * (q[i] + 3 * q[i + 1] + 3 * q[i + 2] + q[i + 3])
    return volumen


def newton_cotes_cuatro(q, h):
    volumen = 0.0
    for i in range(0, len(q) - 4, 4):
        volumen += (2 * h / 45) * (7 * q[i] + 32 * q[i + 1] + 12 * q[i + 2] + 32 * q[i + 3] + 7 * q[i + 4])
    return volumen

def calcular_exceso(v_simpson_13, h):
    volumen_base = (268.15 * 12 * h) / (10**6)
    volumen_exceso = v_simpson_13 - volumen_base
    porcentaje = (volumen_exceso / 1544) * 100
    return volumen_base, volumen_exceso, porcentaje


def p4_main():
    h = 86400
    caudal_datos = datos_caudal()[1:]
    q = []
    for dato in caudal_datos:
        if 0 <= int(dato[1]) <= 12:
            q.append(float(dato[2]))

    v_trapecio = trapecio(q, h) / (10**6)
    v_simpson_13 = simpson_un_tercio(q, h) / (10**6)
    v_simpson_38 = simpson_tres_octavos(q, h) / (10**6)
    v_newton_cotes = newton_cotes_cuatro(q, h) / (10**6)

    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", "Respuesta_p4.md"), "w") as archivo:
        print("# Respuesta Problema 4 - Volumen de la crecida (integracion numerica)", file=archivo)

        print("\n## 1. Volumen total segun cada metodo\n", file=archivo)
        print("Paso h = 86400 s (1 dia). Datos de caudal entre los dias 0 y 12.\n", file=archivo)
        print("| Metodo | Volumen (millones de m3) |\n|---|---|", file=archivo)
        #1.
        print(f"| Trapecio | {v_trapecio} |", file=archivo)
        #2.
        print(f"| Simpson 1/3 | {v_simpson_13} |", file=archivo)
        #3.
        print(f"| Simpson 3/8 | {v_simpson_38} |", file=archivo)
        #4.
        print(f"| Newton-Cotes de cuatro intervalos | {v_newton_cotes} |", file=archivo)

        #5
        base, exceso, porcentaje = calcular_exceso(v_simpson_13, h)
        print("\n## 2. Volumen excedente por el temporal\n", file=archivo)
        print("Se utiliza el volumen obtenido con Simpson 1/3.\n", file=archivo)
        print("| Medida | Valor |\n|---|---|", file=archivo)
        print(f"| Volumen sin temporal | {base} millones de m3 |", file=archivo)
        print(f"| Volumen excedente | {exceso} millones de m3 |", file=archivo)
        print(f"| Porcentaje capacidad Colbun | {porcentaje} % |", file=archivo)
p4_main()