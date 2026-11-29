# utilidades.py
# Tema 2: funciones y modularidad
# Tema 3: ordenamiento de listas
# Tema 4: cadenas de caracteres y arreglos paralelos
# Tema 7: recursividad

# Validar el número de guía
def validar_guia(guia):
    return len(guia.strip()) >= 6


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
