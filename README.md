# Inventario y ventas de repuestos

Aplicación web local para consultar la compatibilidad de un repuesto, registrar una venta y detectar qué productos hay que reponer. Desarrollada con Python, Django y SQLite.

## Recorrido de demostración

Los datos de ejemplo son ficticios. El comando de carga crea seis productos y una venta de dos juegos de pastillas de freno y un filtro de aire.

| Qué probar | Resultado esperado |
| --- | --- |
| Consultar el tablero después de cargar los datos | Seis productos activos, dos por reponer y una venta de $299.000 COP si se carga y consulta el mismo día UTC. |
| Buscar `SUV` en Productos | Aparecen las pastillas delanteras y el disco de freno compatibles. |
| Buscar `DEMO01` en Clientes | Aparece el cliente de demostración asociado a la placa. |
| Registrar una venta de una unidad de la referencia `PF-220` | Las existencias bajan de dos a una. El precio de venta del juego es de $129.000 COP. |

## Instalación local

Usa Python 3.12 o 3.13. Desde la carpeta que contiene `manage.py`, ejecuta el bloque correspondiente a tu sistema. Usa una carpeta nueva para la demostración.

### Windows con PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(48))"
$env:DJANGO_DEBUG = "1"
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py cargar_demo
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Si tienes Python 3.13, cambia `-3.12` por `-3.13` en la primera línea.

### macOS y Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export DJANGO_DEBUG=1
python manage.py migrate
python manage.py cargar_demo
python manage.py test
python manage.py runserver 127.0.0.1:8000
```

Abre [el tablero local](http://127.0.0.1:8000/). Para volver a ejecutar la aplicación en una nueva terminal, vuelve a definir las variables de entorno y ejecuta el servidor con el Python del entorno virtual. La clave que se genera en estos ejemplos dura una sesión.

El comando opcional `cargar_demo` solo funciona si el catálogo, las categorías, las ventas y los clientes están vacíos. Las pruebas usan una base aislada.

## Cómo funciona

- **Catálogo.** El modelo de producto registra la marca, referencia, código de barras, compatibilidad, ubicación, costo, precio y existencias mínimas.
- **Ventas.** Al guardar una línea de venta, se valida la disponibilidad, se actualizan las existencias y se recalcula el total con el descuento.
- **Tablero.** El ORM de Django calcula el valor del inventario a precio de compra y cuenta las referencias que llegaron al mínimo.
- **Pruebas.** Se verifican totales, control de existencias, alertas del tablero, búsqueda de productos y clientes, y protección frente a la recarga de datos de demostración.

## Alcance

Esta versión es una demostración local para un solo operador. Los formularios de negocio no exigen autenticación. Usa únicamente datos ficticios y mantén el servidor en la interfaz local. Un despliegue real requeriría permisos por usuario, control de ventas simultáneas y una configuración de producción.
