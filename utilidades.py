# utilidades.py
# Tema 2: funciones y modularidad
# Tema 3: ordenamiento de listas
# Tema 4: cadenas de caracteres y arreglos paralelos
# Tema 7: recursividad

# Si la regla cambia, se modifica en un solo lugar (Tema 6)
LARGO_MINIMO_GUIA = 6


# Validar el número de guía
def validar_guia(guia):
    guia = guia.strip()
    return len(guia) >= LARGO_MINIMO_GUIA and "|" not in guia and " " not in guia


# Validar que los textos no estén vacíos
def validar_texto(texto):
    return texto.strip() != "" and "|" not in texto


# Validar cantidades
def validar_cantidad(cantidad, permitir_cero=False):
    try:
        numero = int(cantidad)

        if permitir_cero:
            return numero >= 0

        return numero > 0

    except ValueError:
        return False


# Quitar espacios de sobra: "  Yuli   Alva " pasa a "Yuli Alva" (Tema 4)
def limpiar_texto(texto):
    palabras = texto.split()
    return " ".join(palabras)


# Calcular la diferencia (se usa en varios lugares, por eso es una función)
def calcular_diferencia(solicitadas, recibidas):
    return solicitadas - recibidas


# Saber el estado de una recepción según su diferencia
def obtener_estado(diferencia):
    if diferencia > 0:
        return "INCOMPLETA"
    elif diferencia < 0:
        return "EXCEDENTE"
    else:
        return "CONFORME"


# Mostrar los datos de una recepción
def mostrar_recepcion(datos):

    diferencia = int(datos[6])

    print("\nNúmero de guía:", datos[0])
    print("Proveedor:", datos[1])
    print("Producto:", datos[2])
    print("Presentación:", datos[3])
    print("Cantidad solicitada:", datos[4])
    print("Cantidad recibida:", datos[5])
    print("Estado:", obtener_estado(diferencia))

    if diferencia > 0:
        print("Faltantes:", diferencia)
    elif diferencia < 0:
        print("Unidades adicionales:", abs(diferencia))


# Mostrar una lista de recepciones con todos sus datos
def mostrar_recepciones(recepciones):

    if len(recepciones) == 0:
        print("No hay recepciones para mostrar.")
        return

    print("\n===== RECEPCIONES =====")

    for datos in recepciones:
        mostrar_recepcion(datos)