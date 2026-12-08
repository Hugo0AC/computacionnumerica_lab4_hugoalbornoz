def cargar_datos(ruta):
    datos = []
    with open(ruta, 'r', encoding = "utf-8") as archivo:
        datos_archivo = archivo.readlines()

    for linea in datos_archivo:
        datos.append(linea.strip().split(','))
    return datos

def datos_caudal():
    ruta = "data\\caudal_maule.csv"
    return cargar_datos(ruta)

def datos_lluvia():
    ruta = "data\\lluvia_talca.csv"
    return cargar_datos(ruta)
