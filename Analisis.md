# DATOS DEL PROYECTO

**Nombre del proyecto:** Control de recepción de productos KFC

**Nombre del profesor:** [DANNY MANUEL HERRERA]

**Integrantes:**
- [JACK ANDERSON CRUZ ARTEAGA]
- [CARLOS LEONARDO LAVADO DE LA CRUZ]
- [EDUARDO SEBASTIAN MUÑOZ ZURITA]



# Análisis del proceso de recepción de productos en KFC  

## 1. Problema identificado 

Durante la observación del proceso de recepción de productos se identificó que el registro de cantidades se realiza manualmente. Esta situación puede ocasionar errores de escritura, pérdida de información, dificultades para consultar registros anteriores y diferencias entre las cantidades solicitadas y recibidas.

Por ejemplo, en una recepción se solicitaron 40 cajas de pollo fresco troceado, pero se recibieron 38, identificándose 2 cajas faltantes.

## 2. Objetivo

Desarrollar un prototipo en Python que permita registrar, almacenar, mostrar, buscar, modificar, eliminar, ordenar y resumir las recepciones de productos, facilitando el control de las cantidades solicitadas y recibidas.

## 3. Entradas, procesos y salidas

### Entradas
- Número de guía.
- Nombre del proveedor.
- Nombre del producto.
- Presentación del producto.
- Cantidad solicitada.
- Cantidad recibida.

### Procesos
- Validar los datos ingresados.
- Comparar las cantidades solicitadas y recibidas.
- Calcular las diferencias.
- Guardar los registros en un archivo.
- Cargar los registros en una lista.
- Mostrar y buscar recepciones (por guía, proveedor o producto).
- Filtrar las recepciones incompletas.
- Ordenar las recepciones por guía o por faltantes.
- Modificar y eliminar recepciones.
- Calcular un resumen y un reporte por proveedor.
- Crear y restaurar una copia de seguridad.

### Salidas
- Confirmación del registro.
- Cantidad de productos faltantes.
- Cantidad de productos adicionales.
- Estado de conformidad.
- Información de las recepciones registradas.
- Tablas de recepciones ordenadas o filtradas.
- Resumen de recepciones y nivel de cumplimiento.
- Reporte de faltantes por proveedor.
- Archivo respaldo.dat con la copia de seguridad.

## 4. Pseudocódigo

INICIO

Mostrar menú principal.

Mientras la opción no sea salir:

    Solicitar opción.

    Si opción es 1:
        Solicitar y validar los datos de la recepción.
        Verificar que la guía no esté repetida.
        Limpiar los textos y calcular la diferencia.
        Guardar la recepción en el archivo.

    Si opción es 2:
        Cargar las recepciones en una lista.
        Mostrar los registros.

    Si opción es 3:
        Solicitar número de guía.
        Buscar la recepción en la lista.
        Mostrar resultado.

    Si opción es 4:
        Solicitar un texto.
        Buscar el texto en proveedor y producto.
        Mostrar las coincidencias en una tabla.

    Si opción es 5:
        Quedarse con las recepciones que tienen faltantes.
        Mostrarlas en una tabla.

    Si opción es 6:
        Pedir el criterio de orden (guía o faltantes).
        Ordenar una copia de la lista.
        Mostrar la tabla ordenada.

    Si opción es 7:
        Buscar la recepción por guía.
        Pedir las nuevas cantidades y recalcular la diferencia.
        Guardar el cambio en el archivo.

    Si opción es 8:
        Buscar la recepción por guía.
        Pedir confirmación.
        Eliminarla de la lista y guardar el archivo.

    Si opción es 9:
        Contar recepciones por estado.
        Calcular el cumplimiento.
        Sumar los faltantes con un bucle y con recursividad.
        Comprobar que ambos resultados coinciden.

    Si opción es 10:
        Agrupar las recepciones por proveedor con arreglos paralelos.
        Mostrar recepciones y faltantes de cada proveedor.

    Si opción es 11:
        Copiar recepciones.txt a respaldo.dat (binario).

    Si opción es 12:
        Pedir confirmación.
        Copiar respaldo.dat a recepciones.txt.

    Si opción es 13:
        Finalizar programa.

FIN

## 5. Pruebas del prototipo

Las siguientes pruebas se ejecutan en la terminal y sus resultados se registran aquí para poder repetirlas cada vez que se cambie el código.

| Prueba | Datos o acción | Resultado esperado | Resultado obtenido |
|---|---|---|---|
| 1 | Solicitar 40 y recibir 38 | Mostrar 2 faltantes | El programa identificó que se solicitaron 40 cajas y se recibieron 38, por lo que calculó correctamente 2 cajas faltantes y registró la recepción|
| 2 | Solicitar 40 y recibir 40 | Mostrar recepción conforme | . El programa comprobó que las 40 cajas solicitadas coinciden con las 40 cajas recibidas y registró la recepción como conforme.|
| 3 | Ingresar cantidad negativa | Rechazar el dato |El programa rechazó el valor negativo (-5), mostrando el mensaje «La cantidad solicitada debe ser mayor que cero» y evitando registrar la recepción. |
| 4 | Ingresar letras en la cantidad | Rechazar el dato |El programa rechazó las letras ingresadas en la cantidad y mostró un mensaje indicando que debe ser un número mayor que cero. |
| 5 | Buscar guía registrada | Mostrar la recepción |Prueba realizada correctamente. El programa encontró la recepción mediante su número de guía y mostró los datos registrados, identificando 2 cajas faltantes. |
| 6 | Buscar guía inexistente | Mostrar que no se encontró | Prueba realizada correctamente. El programa no encontró la guía ingresada porque no existe en los registros almacenados. |
| 7 | Registrar una guía que ya existe | Rechazar el dato | El programa mostró «Esa guía ya fue registrada.» y no guardó el registro. |
| 8 | Guía con espacios o con menos de 6 caracteres | Rechazar el dato | El programa mostró «Número de guía inválido (mínimo 6 caracteres, sin espacios ni \|)» y volvió al menú. |
| 9 | Registrar proveedor «Frescos  SAC» con dos espacios | Guardar el texto limpio | El programa guardó «Frescos SAC» con un solo espacio. |
| 10 | Buscar «papa» por proveedor o producto | Mostrar las coincidencias | El programa mostró en una tabla la recepción del producto «Papa amarilla seleccionada». |
| 11 | Ver recepciones incompletas | Mostrar solo las que tienen faltantes | El programa mostró únicamente las recepciones con faltantes y omitió la conforme y la que tenía unidades adicionales. |
| 12 | Ordenar por guía | Lista de A a Z | El programa mostró las guías en orden ascendente: GR-001-004587, GR-001-004588, GR-009-000001 y GR-009-000003. |
| 13 | Ordenar por faltantes | De mayor a menor | El programa mostró primero la recepción con 15 faltantes y después la de 2 faltantes. |
| 14 | Editar la recepción con 20 solicitadas y 5 recibidas, cambiando la recibida a 18 | Recalcular la diferencia y guardar | El programa actualizó la recepción y mostró 2 faltantes en lugar de 15. |
| 15 | Eliminar una recepción respondiendo «n» y luego «s» | Cancelar y luego eliminar | Con «n» mostró «Operación cancelada» y con «s» eliminó la recepción. |
| 16 | Ver resumen | Mostrar totales y comprobar la recursividad | El programa mostró 4 recepciones y 100.8 % de cumplimiento. El total de faltantes con bucle (4) coincidió con el recursivo (4). |
| 17 | Reporte por proveedor | Mostrar recepciones y faltantes de cada proveedor | El programa mostró las recepciones y los faltantes de Yuli Alva, Frescos SAC y Lácteos del Sur. |
| 18 | Crear respaldo, borrar una recepción y restaurar | Recuperar los datos | El programa creó respaldo.dat y, al restaurarlo, volvió a aparecer la recepción eliminada. |

## 6. Validaciones y correcciones

El prototipo incorpora validaciones para comprobar que el número de guía tenga una longitud mínima y no tenga espacios ni el símbolo |, que los campos de texto no estén vacíos y que las cantidades ingresadas sean numéricas y válidas. Además, no se permite registrar una guía repetida y se pide confirmación antes de eliminar una recepción o restaurar un respaldo.

Las pruebas permitieron identificar errores que se corrigieron durante el desarrollo, y cada corrección quedó registrada como un commit `fix` en el historial de GitHub.

## 7. Recursos de programación utilizados

- **Tema 1: Control de versiones y estructuras fundamentales.** Git y GitHub con una rama y commits progresivos por integrante. Estructuras secuencial, condicional (`if`, `elif`, `else`) y repetitiva (`while` y `for`).
- **Tema 2: Funciones y modularidad.** El programa está separado en `main.py`, `utilidades.py` y `almacenamiento.py`. Las funciones reciben parámetros, devuelven valores y se importan entre módulos.
- **Tema 3: Arreglos y procesamiento de datos lineales.** La lista `recepciones` es una lista de listas (matriz) y se accede con `recepciones[fila][columna]`. Se aplican inserción (`append`), búsqueda lineal (`obtener_posicion`), modificación (`actualizar_recepcion`), eliminación (`pop`) y ordenamiento por selección (`ordenar_por_guia`) y por burbuja (`ordenar_por_faltantes`).
- **Tema 4: Cadenas de caracteres y arreglos paralelos.** Se usan `strip`, `split`, `join`, `upper`, `lower`, el operador `in`, recortes como `[:14]` y `ljust`. El reporte por proveedor usa tres listas paralelas: proveedores, cantidad de recepciones y faltantes.
- **Tema 5: Archivos de texto y binarios.** Se aplican las cuatro operaciones en orden (abrir, leer, escribir y cerrar) sobre `recepciones.txt`. Cada línea tiene una forma predecible con campos separados por `|` y se lee de vuelta con `split`. La copia de seguridad `respaldo.dat` usa los modos binarios `rb` y `wb`.
- **Tema 6: Mantenimiento.** Ver la sección 8.
- **Tema 7: Recursividad.** La función `total_faltantes_recursivo` suma los faltantes y se compara con la versión con bucle. Ver la sección 8.

## 8. Mantenimiento y recursividad

### Cómo se facilita el mantenimiento
- **Cálculos repetidos:** la diferencia se calcula solo en `calcular_diferencia`, el estado solo en `obtener_estado` y los datos se muestran solo con `mostrar_recepcion`. Antes, el mismo código de mostrar estaba escrito dos veces. Ahora el registro, la edición, las tablas y el resumen reutilizan esas funciones.
- **Nombres claros:** las funciones se llaman por lo que hacen (`filtrar_incompletas`, `buscar_recepcion`, `crear_respaldo`) y cada una tiene un comentario.
- **Cambios difíciles:** el nombre de los archivos y el largo mínimo de la guía están en constantes (`ARCHIVO`, `RESPALDO` y `LARGO_MINIMO_GUIA`). Si una regla cambia, se modifica en un solo lugar. Además, cada módulo se encarga de una sola cosa.
- **Pruebas no registradas:** la sección 5 registra cada prueba con su resultado, y se repiten después de cada cambio para comprobar que nada dejó de funcionar.

La reutilización evita escribir el mismo código en varios lugares, la legibilidad permite que otro integrante entienda el programa sin preguntar, y las pruebas registradas confirman que un cambio no rompió lo que ya funcionaba.

### Recursividad
La función `total_faltantes_recursivo(recepciones, indice)` sigue los cuatro pasos:
- **Reducir:** en cada llamada se pasa a la siguiente posición (`indice + 1`).
- **Detener:** cuando `indice` llega al final de la lista, devuelve 0.
- **Retornar:** devuelve los faltantes de la posición actual más el resultado de la llamada siguiente.
- **Comprobar:** el resumen compara este resultado con `total_faltantes_bucle` y muestra si coinciden.

La versión con bucle es más corta y usa menos memoria. La recursiva muestra cómo un problema se reduce a uno más pequeño hasta llegar al caso base.

## 9. Conclusión

El prototipo permite organizar el registro de recepción de productos mediante herramientas de programación en Python. Su funcionamiento facilita la identificación de diferencias entre las cantidades solicitadas y recibidas, además de permitir consultar, modificar, ordenar y respaldar la información almacenada.