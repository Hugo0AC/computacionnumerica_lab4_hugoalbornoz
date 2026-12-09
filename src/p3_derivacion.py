import os
from obtener_datos import datos_lluvia, datos_caudal

def encontrar_xs(datos, puntos_x0):
    x_s = []
    j = 0
    for i in range(0, len(datos)):
        if datos[i][0] == str(puntos_x0[j]):
            x_s.append([datos[i - 1][1], datos[i + 1][1]])
            if j < len(puntos_x0) - 1:
                j += 1
    return x_s


def diferencia_centrada(puntos, h):
    derivada1 = (float(puntos[1]) - float(puntos[0])) / (2 * h)
    return derivada1

def convertir_volumen(intensidad, area_km2):
    area_m2 = area_km2 * 1000000
    return (intensidad / 1000) * area_m2


def p3_main():
    puntos_x0_lluvia = [6, 18, 30, 54, 78]
    puntos_x0_caudal = [1, 2, 3, 4, 5, 6, 7]
    lluvia = datos_lluvia()[1:]
    caudal_datos = datos_caudal()[1:]
    caudal = [[datos[1], datos[2]] for datos in caudal_datos]

    pares_xs_lluvia = encontrar_xs(lluvia, puntos_x0_lluvia)
    pares_xs_caudal = encontrar_xs(caudal, puntos_x0_caudal)
    
    diferencia_lluvia = []
    diferencia_caudal = []

    for par_lluvia in pares_xs_lluvia:
        diferencia_lluvia.append(diferencia_centrada(par_lluvia, 3))

    for par_caudal in pares_xs_caudal:
        diferencia_caudal.append(diferencia_centrada(par_caudal, 1))

    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", "Respuesta_p3.md"), "w") as archivo:
        print("# Respuesta Problema 3 - Diferencia centrada (lluvia y caudal)", file=archivo)

        #1. Tabla 1)
        print("\n## 1. Intensidad de lluvia (diferencia centrada, h = 3)\n", file=archivo)
        print("| Hora (t) | Intensidad de lluvia (mm/h) |\n|---|---|", file=archivo)
        for x0, valor in zip(puntos_x0_lluvia, diferencia_lluvia):
            print(f"| {x0} | {valor} |", file=archivo)
        #4. Tabla 4)
        print("\n## 2. Variacion del caudal (diferencia centrada, h = 1)\n", file=archivo)
        print("| Dia (t) | Variacion de caudal (m3/s por dia) |\n|---|---|", file=archivo)
        for x0, valor in zip(puntos_x0_caudal, diferencia_caudal):
            print(f"| {x0} | {valor} |", file=archivo)

        #voluemn
        intesidad_maxima = max(diferencia_lluvia)
        volumen = convertir_volumen (intesidad_maxima, 232)
        print("\n## 3. Intensidad maxima y volumen\n", file=archivo)
        print("Area utilizada: 232 km2\n", file=archivo)
        print(f"| Medida | Valor |\n"
            f"|---|---|\n"
            f"| Intensidad maxima | {intesidad_maxima} |\n"
            f"| Volumen | {volumen} |", file=archivo)

p3_main()