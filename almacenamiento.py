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