# Control de recepción de productos KFC

Programa en Python, hecho para la terminal, que registra lo que llega en cada recepción de productos y avisa cuando **faltan o sobran unidades**.

## ¿Qué problema resuelve?
Antes, las cantidades se anotaban a mano, y eso causaba errores, registros perdidos y diferencias difíciles de encontrar.

Por ejemplo: se solicitaron **40 cajas** de pollo fresco troceado, pero llegaron **38**. El programa guarda la recepción y marca que **faltan 2 cajas**.

## ¿Qué puede hacer?
| # | Opción | Para qué sirve |
|---|---|---|
| 1 | Registrar recepción | Guarda una recepción nueva. Valida los datos y no deja repetir una guía |
| 2 | Mostrar recepciones | Muestra todas las recepciones registradas |
| 3 | Buscar por guía | Encuentra una recepción con su número de guía |
| 4 | Buscar por proveedor o producto | Busca con solo una parte del texto, por ejemplo `pollo` |
| 5 | Ver recepciones incompletas | Muestra solo las que tienen faltantes |
| 6 | Ordenar recepciones | Ordena por guía (A-Z) o por faltantes (de mayor a menor) |
| 7 | Editar cantidades | Corrige lo solicitado y lo recibido de una recepción |
| 8 | Eliminar una recepción | La borra, después de pedir confirmación |
| 9 | Ver resumen | Cuántas recepciones están conformes, incompletas o con unidades de más, y el porcentaje de cumplimiento |
| 10 | Reporte por proveedor | Cuántas recepciones y cuántos faltantes tiene cada proveedor |
| 11 | Crear respaldo | Guarda una copia de seguridad en `respaldo.dat` |
| 12 | Restaurar respaldo | Recupera los datos desde esa copia |
| 13 | Salir | Cierra el programa |

## ¿Cómo se usa?
**Lo que necesitas:** tener **Python 3** instalado.

**Pasos:**
1. Descarga o clona el repositorio:
   ```bash
   git clone https://github.com/CarlosLVD/KFC.git
   cd KFC
   ```
2. Ejecuta el programa desde esa carpeta:
   ```bash
   python main.py
   ```
3. Elige una opción escribiendo su número y pulsando Enter.

## Ejemplo
Se registra la recepción de las 40 cajas de pollo (opción 1):

```
Número de guía: GR-001-004587
Nombre del proveedor: Yuli Alva
Nombre del producto: Pollo fresco troceado
Presentación del producto: Caja de 20kg
Cantidad solicitada: 40
Cantidad recibida: 38
Recepción registrada correctamente.

Número de guía: GR-001-004587
Proveedor: Yuli Alva
Producto: Pollo fresco troceado
Presentación: Caja de 20kg
Cantidad solicitada: 40
Cantidad recibida: 38
Estado: INCOMPLETA
Faltantes: 2
```

## ¿Cómo se guardan los datos?
En el archivo `recepciones.txt`, que el programa **crea solo** al registrar la primera recepción. Cada línea es una recepción y sus datos van separados por `|`:

```
GR-001-004587|Yuli Alva|Pollo fresco troceado|Caja de 20kg|40|38|2
```
El orden es: guía, proveedor, producto, presentación, solicitadas, recibidas y diferencia.

Los datos de prueba no se suben al repositorio.

## Estructura del proyecto
```
KFC/
├── main.py             # Menú principal
├── utilidades.py       # Validaciones, ordenamiento, reportes y pantalla
├── almacenamiento.py   # Lectura y escritura de archivos
├── README.md           # Este archivo
└── Analisis.md         # Análisis, pruebas y explicación del proyecto
```

## Integrantes
| Integrante | Parte del proyecto | Archivo |
|---|---|---|
| Jack Anderson Cruz Arteaga | Guardar, leer, buscar, modificar y eliminar datos, y respaldos | `almacenamiento.py` |
| Eduardo Sebastián Muñoz Zurita | Validaciones, ordenamiento, reportes y resumen | `utilidades.py` |
| Carlos Leonardo Lavado de la Cruz | Menú principal y conexión de todo el programa | `main.py` |

**Profesor:** Danny Manuel Herrera

## ¿Cómo trabajó el equipo?
Cada integrante trabajó en su propia rama y subió sus cambios con commits pequeños, para que se vea el progreso:

| Rama | Responsable |
|---|---|
| `feature/almacenamiento` | Jack Anderson |
| `feature/utilidades` | Eduardo Sebastián |
| `feature/main` | Carlos Leonardo |

Al final, las tres ramas se unieron a `main` con Pull Requests.

## Más información
Las pruebas realizadas, el pseudocódigo y la explicación del mantenimiento y la recursividad están en [`Analisis.md`](Analisis.md).
