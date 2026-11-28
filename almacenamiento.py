# Modulo de almacenamiento de recepciones
# Manejo de archivos de texto y binarios

ARCHIVO = "recepciones.txt"
RESPALDO = "respaldo.dat"


def cargar_recepciones():
    recepciones = []

    try:
        archivo = open(ARCHIVO, "r", encoding="utf-8")

        for linea in archivo:
            datos = linea.strip().split("|")

            if len(datos) == 7:
                recepciones.append(datos)

        archivo.close()

    except FileNotFoundError:
        pass

    return recepciones

def guardar_todas(recepciones):
    archivo = open(ARCHIVO, "w", encoding="utf-8")

    for datos in recepciones:
        linea = "|".join(datos)
        archivo.write(linea + "\n")

    archivo.close()

def agregar_recepcion(recepcion):
    archivo = open(ARCHIVO, "a", encoding="utf-8")

    linea = "|".join(recepcion)
    archivo.write(linea + "\n")

    archivo.close()

def obtener_posicion(recepciones, guia):

    for i in range(len(recepciones)):
        if recepciones[i][0].upper() == guia.strip().upper():
            return i

    return -1

def buscar_recepcion(guia):
    recepciones = cargar_recepciones()
    posicion = obtener_posicion(recepciones, guia)

    if posicion == -1:
        return None

    return recepciones[posicion]


def existe_guia(guia):
    recepcion = buscar_recepcion(guia)

    if recepcion is None:
        return False

    return True

def buscar_por_texto(texto):
    texto = texto.strip().lower()
    recepciones = cargar_recepciones()
    resultados = []

    for datos in recepciones:
        proveedor = datos[1].lower()
        producto = datos[2].lower()

        if texto in proveedor or texto in producto:
            resultados.append(datos)

    return resultados

def actualizar_recepcion(guia, solicitadas, recibidas, diferencia):
    recepciones = cargar_recepciones()
    posicion = obtener_posicion(recepciones, guia)

    if posicion == -1:
        return False

    recepciones[posicion][4] = str(solicitadas)
    recepciones[posicion][5] = str(recibidas)
    recepciones[posicion][6] = str(diferencia)

    guardar_todas(recepciones)

    return True

def eliminar_recepcion(guia):
    recepciones = cargar_recepciones()
    posicion = obtener_posicion(recepciones, guia)

    if posicion == -1:
        return False

    recepciones.pop(posicion)
    guardar_todas(recepciones)

    return True

def crear_respaldo():

    try:
        origen = open(ARCHIVO, "rb")
        contenido = origen.read()
        origen.close()

    except FileNotFoundError:
        return False

    destino = open(RESPALDO, "wb")
    destino.write(contenido)
    destino.close()

    return True

def restaurar_respaldo():

    try:
        origen = open(RESPALDO, "rb")
        contenido = origen.read()
        origen.close()

    except FileNotFoundError:
        return False

    destino = open(ARCHIVO, "wb")
    destino.write(contenido)
    destino.close()

    return True