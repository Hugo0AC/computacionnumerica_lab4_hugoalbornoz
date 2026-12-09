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

    #1.
    print(v_trapecio)
    #2.
    print(v_simpson_13)
    #3.
    print(v_simpson_38)
    #4.
    print(v_newton_cotes)

    #5
    base, exceso, porcentaje = calcular_exceso(v_simpson_13, h)
    print("Volumen sin temporal:", base, "millones de m3")
    print("Volumen excedente:", exceso, "millones de m3")
    print("Porcentaje capacidad Colbun:", porcentaje, "%")
p4_main()