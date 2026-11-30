from almacenamiento import (
    cargar_recepciones,
    agregar_recepcion,
    buscar_recepcion,
    existe_guia,
    buscar_por_texto,
    actualizar_recepcion,
    eliminar_recepcion,
    crear_respaldo,
    restaurar_respaldo
)
from utilidades import (
    validar_guia,
    validar_texto,
    validar_cantidad,
    calcular_diferencia,
    mostrar_recepcion,
    mostrar_recepciones,
    limpiar_texto,
    mostrar_tabla,
    filtrar_incompletas,
    ordenar_por_guia,
    ordenar_por_faltantes,
    mostrar_resumen,
    mostrar_reporte_proveedores
)


# Menú principal
def menu():

    while True:

        print("\n===== CONTROL DE RECEPCIÓN DE PRODUCTOS KFC =====")
        print("1. Registrar recepción")
        print("2. Mostrar recepciones")
        print("3. Buscar recepción por guía")
        print("4. Buscar por proveedor o producto")
        print("5. Ver recepciones incompletas")
        print("6. Ordenar recepciones")
        print("7. Editar cantidades de una recepción")
        print("8. Eliminar una recepción")
        print("9. Ver resumen")
        print("10. Reporte por proveedor")
        print("11. Crear respaldo (archivo binario)")
        print("12. Restaurar respaldo")
        print("13. Salir")

        opcion = input("Seleccione una opción: ").strip()

        # Registrar una recepción
        if opcion == "1":

            guia = input("Número de guía: ").strip()

            if not validar_guia(guia):
                print("Número de guía inválido (mínimo 6 caracteres, sin espacios ni |).")
                continue

            if existe_guia(guia):
                print("Esa guía ya fue registrada.")
                continue

            proveedor = input("Nombre del proveedor: ").strip()

            if not validar_texto(proveedor):
                print("El proveedor no puede estar vacío ni contener |.")
                continue

            producto = input("Nombre del producto: ").strip()

            if not validar_texto(producto):
                print("El producto no puede estar vacío ni contener |.")
                continue

            presentacion = input("Presentación del producto: ").strip()

            if not validar_texto(presentacion):
                print("La presentación no puede estar vacía ni contener |.")
                continue

            solicitadas = input("Cantidad solicitada: ").strip()

            if not validar_cantidad(solicitadas):
                print("La cantidad solicitada debe ser mayor que cero.")
                continue

            recibidas = input("Cantidad recibida: ").strip()

            if not validar_cantidad(recibidas, permitir_cero=True):
                print("La cantidad recibida no puede ser negativa.")
                continue

            guia = guia.upper()
            proveedor = limpiar_texto(proveedor)
            producto = limpiar_texto(producto)
            presentacion = limpiar_texto(presentacion)

            solicitadas = int(solicitadas)
            recibidas = int(recibidas)
            diferencia = calcular_diferencia(solicitadas, recibidas)

            recepcion = [guia, proveedor, producto, presentacion,
                         str(solicitadas), str(recibidas), str(diferencia)]

            agregar_recepcion(recepcion)

            print("Recepción registrada correctamente.")
            mostrar_recepcion(recepcion)

        # Mostrar las recepciones
        elif opcion == "2":

            recepciones = cargar_recepciones()
            mostrar_recepciones(recepciones)

        # Buscar una recepción por guía
        elif opcion == "3":

            guia = input("Ingrese el número de guía: ").strip()
            datos = buscar_recepcion(guia)

            if datos == None:
                print("No se encontró la recepción.")
            else:
                print("\n===== RECEPCIÓN ENCONTRADA =====")
                mostrar_recepcion(datos)

        # Buscar por proveedor o producto
        elif opcion == "4":

            texto = input("Escriba el proveedor o producto a buscar: ").strip()

            if texto == "":
                print("Debe escribir algo para buscar.")
                continue

            resultados = buscar_por_texto(texto)
            mostrar_tabla(resultados, "RESULTADOS DE LA BÚSQUEDA")

        # Mostrar solo las recepciones incompletas
        elif opcion == "5":

            recepciones = cargar_recepciones()
            incompletas = filtrar_incompletas(recepciones)
            mostrar_tabla(incompletas, "RECEPCIONES INCOMPLETAS")

        # Ordenar las recepciones
        elif opcion == "6":

            print("\n1. Por número de guía (A-Z)")
            print("2. Por faltantes (de mayor a menor)")
            criterio = input("Seleccione el orden: ").strip()
            recepciones = cargar_recepciones()

            if criterio == "1":
                ordenadas = ordenar_por_guia(recepciones)
                mostrar_tabla(ordenadas, "ORDENADAS POR GUÍA")
            elif criterio == "2":
                ordenadas = ordenar_por_faltantes(recepciones)
                mostrar_tabla(ordenadas, "ORDENADAS POR FALTANTES")
            else:
                print("Opción incorrecta.")

        # Modificar las cantidades de una recepción
        elif opcion == "7":

            guia = input("Ingrese el número de guía a editar: ").strip()
            datos = buscar_recepcion(guia)

            if datos == None:
                print("No se encontró la recepción.")
                continue

            print("\nDatos actuales:")
            mostrar_recepcion(datos)

            solicitadas = input("Nueva cantidad solicitada: ").strip()

            if not validar_cantidad(solicitadas):
                print("La cantidad solicitada debe ser mayor que cero.")
                continue

            recibidas = input("Nueva cantidad recibida: ").strip()

            if not validar_cantidad(recibidas, permitir_cero=True):
                print("La cantidad recibida no puede ser negativa.")
                continue

            diferencia = calcular_diferencia(int(solicitadas), int(recibidas))
            actualizar_recepcion(guia, int(solicitadas), int(recibidas), diferencia)

            print("Recepción actualizada.")
            mostrar_recepcion(buscar_recepcion(guia))

        # Eliminar una recepción
        elif opcion == "8":

            guia = input("Ingrese el número de guía a eliminar: ").strip()
            datos = buscar_recepcion(guia)

            if datos == None:
                print("No se encontró la recepción.")
            else:
                mostrar_recepcion(datos)
                respuesta = input("¿Seguro que desea eliminarla? (s/n): ").strip().lower()

                if respuesta == "s":
                    eliminar_recepcion(guia)
                    print("Recepción eliminada.")
                else:
                    print("Operación cancelada.")

        # Mostrar el resumen
        elif opcion == "9":

            recepciones = cargar_recepciones()
            mostrar_resumen(recepciones)

        # Mostrar el reporte por proveedor
        elif opcion == "10":

            recepciones = cargar_recepciones()
            mostrar_reporte_proveedores(recepciones)

        # Crear la copia de seguridad
        elif opcion == "11":

            if crear_respaldo():
                print("Respaldo creado en el archivo respaldo.dat")
            else:
                print("No hay datos para respaldar.")

        # Restaurar la copia de seguridad
        elif opcion == "12":

            respuesta = input("Esto reemplazará los datos actuales. ¿Continuar? (s/n): ").strip().lower()

            if respuesta == "s":
                if restaurar_respaldo():
                    print("Respaldo restaurado correctamente.")
                else:
                    print("No existe ningún respaldo.")
            else:
                print("Operación cancelada.")

        # Salir del programa
        elif opcion == "13":

            print("Programa finalizado.")
            break

        else:

            print("Opción incorrecta. Intente nuevamente.")


menu()