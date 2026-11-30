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


# Mostrar una tabla compacta: [:14] recorta y ljust alinea (Tema 4)
def mostrar_tabla(recepciones, titulo):

    if len(recepciones) == 0:
        print("No hay recepciones para mostrar.")
        return

    print("\n=====", titulo, "=====")
    print("GUÍA".ljust(15), "PROVEEDOR".ljust(14), "PRODUCTO".ljust(17), "SOL.", "REC.", "ESTADO")

    for datos in recepciones:

        guia = datos[0][:14]
        proveedor = datos[1][:13]
        producto = datos[2][:16]
        estado = obtener_estado(int(datos[6]))

        print(guia.ljust(15), proveedor.ljust(14), producto.ljust(17),
              datos[4].rjust(4), datos[5].rjust(4), estado)


# Quedarse solo con las recepciones incompletas (con faltantes)
def filtrar_incompletas(recepciones):

    incompletas = []

    for datos in recepciones:

        if int(datos[6]) > 0:
            incompletas.append(datos)

    return incompletas


# Ordenar por guía de A a Z con el método de selección (Tema 3)
def ordenar_por_guia(recepciones):

    lista = recepciones[:]      # copia, para no cambiar la lista original
    n = len(lista)

    for i in range(n - 1):

        menor = i

        for j in range(i + 1, n):
            if lista[j][0].upper() < lista[menor][0].upper():
                menor = j

        auxiliar = lista[i]
        lista[i] = lista[menor]
        lista[menor] = auxiliar

    return lista


# Ordenar por faltantes de mayor a menor con el método burbuja (Tema 3)
def ordenar_por_faltantes(recepciones):

    lista = recepciones[:]
    n = len(lista)

    for i in range(n - 1):

        for j in range(n - 1 - i):

            if int(lista[j][6]) < int(lista[j + 1][6]):
                auxiliar = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = auxiliar

    return lista


# Reporte por proveedor usando arreglos paralelos (Tema 4)
def mostrar_reporte_proveedores(recepciones):

    if len(recepciones) == 0:
        print("No hay recepciones registradas.")
        return

    # Tres listas paralelas: la posición i de cada una es del mismo proveedor
    proveedores = []
    cantidad_recepciones = []
    faltantes = []

    for datos in recepciones:

        nombre = datos[1]

        if nombre in proveedores:
            i = proveedores.index(nombre)
        else:
            proveedores.append(nombre)
            cantidad_recepciones.append(0)
            faltantes.append(0)
            i = len(proveedores) - 1

        cantidad_recepciones[i] += 1

        if int(datos[6]) > 0:
            faltantes[i] += int(datos[6])

    print("\n===== REPORTE POR PROVEEDOR =====")

    for i in range(len(proveedores)):
        print(proveedores[i], "- recepciones:", cantidad_recepciones[i],
              "- faltantes:", faltantes[i])


# Sumar los faltantes con un bucle (Tema 7: para comparar con la recursiva)
def total_faltantes_bucle(recepciones):

    total = 0

    for datos in recepciones:

        if int(datos[6]) > 0:
            total += int(datos[6])

    return total


# Sumar los faltantes con recursividad: reducir, detener y retornar (Tema 7)
def total_faltantes_recursivo(recepciones, indice):

    # DETENER: ya se revisaron todas las recepciones
    if indice == len(recepciones):
        return 0

    faltantes = 0

    if int(recepciones[indice][6]) > 0:
        faltantes = int(recepciones[indice][6])

    # REDUCIR: se pasa a la siguiente posición. RETORNAR: se suma el resultado
    return faltantes + total_faltantes_recursivo(recepciones, indice + 1)


# Mostrar un resumen de todas las recepciones
def mostrar_resumen(recepciones):

    if len(recepciones) == 0:
        print("No hay recepciones registradas.")
        return

    conformes = 0
    incompletas = 0
    con_adicionales = 0
    total_solicitadas = 0
    total_recibidas = 0

    for datos in recepciones:

        total_solicitadas += int(datos[4])
        total_recibidas += int(datos[5])

        estado = obtener_estado(int(datos[6]))

        if estado == "INCOMPLETA":
            incompletas += 1
        elif estado == "EXCEDENTE":
            con_adicionales += 1
        else:
            conformes += 1

    cumplimiento = total_recibidas / total_solicitadas * 100

    print("\n===== RESUMEN =====")
    print("Total de recepciones:", len(recepciones))
    print("Conformes:", conformes)
    print("Incompletas:", incompletas)
    print("Con unidades adicionales:", con_adicionales)
    print("Total solicitado:", total_solicitadas)
    print("Total recibido:", total_recibidas)
    print("Cumplimiento:", round(cumplimiento, 1), "%")

    # COMPROBAR: los dos métodos deben dar el mismo resultado (Tema 7)
    con_bucle = total_faltantes_bucle(recepciones)
    con_recursion = total_faltantes_recursivo(recepciones, 0)

    print("Total de faltantes (con bucle):", con_bucle)
    print("Total de faltantes (recursivo):", con_recursion)

    if con_bucle == con_recursion:
        print("Comprobación: ambos resultados coinciden.")
    else:
        print("Comprobación: los resultados NO coinciden.")
