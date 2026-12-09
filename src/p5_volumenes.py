from obtener_datos import datos_lluvia
from p1_newton import obtencion_nodods, newton_atras

def obtener_precipitaciones():
    datos = datos_lluvia()[1:]
    precipitaciones = {}

    for dato in datos:
        precipitaciones[int(dato[0])] = float(dato[1]) if dato[1] != "" else None

    return precipitaciones




def calcular_volumen(precipitaciones):
    volumen = precipitaciones[96] * 232000
    piscinas = volumen / 2500
    return volumen, piscinas


def comparar_lluvia(precipitaciones):
    nodos, valores = obtencion_nodods([39, 42, 45, 51, 54])
    estimado = newton_atras(nodos, valores, 48)
    real = 82.4
    lluvia_23_estimada = estimado - precipitaciones[24]
    lluvia_24_estimada = precipitaciones[72] - estimado

    lluvia_23_real = real - precipitaciones[24]
    lluvia_24_real = precipitaciones[72] - real

    cambio_23 = lluvia_23_real - lluvia_23_estimada
    cambio_24 = lluvia_24_real - lluvia_24_estimada

    return (estimado, lluvia_23_estimada, lluvia_24_estimada,
            lluvia_23_real, lluvia_24_real, cambio_23, cambio_24)


def calcular_integral(precipitaciones):
    return precipitaciones[96] - precipitaciones[0]

def p5_main():
    precipitaciones = obtener_precipitaciones()
    volumen, piscinas = calcular_volumen(precipitaciones)
    comparacion = comparar_lluvia(precipitaciones)
    integral = calcular_integral(precipitaciones)

    print("Inciso 1:", volumen, piscinas)
    print("Inciso 2:", comparacion)
    print("Inciso 3:", integral)




p5_main()


