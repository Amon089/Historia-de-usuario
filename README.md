# Inventario en Memoria con Python

Este proyecto mantiene un inventario en memoria utilizando una lista de diccionarios.  
Cada producto contiene los siguientes campos:

```python
{"nombre": str, "precio": float, "cantidad": int}
````

## Estructura del Proyecto

```
inventario/
|-- app.py
|-- servicios.py
```

### `servicios.py`

Contiene las funciones principales del sistema:

* `agregar_producto(inventario, nombre, precio, cantidad)`: Añade un producto nuevo.
* `mostrar_inventario(inventario)`: Muestra todos los productos registrados.
* `buscar_producto(inventario, nombre)`: Retorna un producto o None si no existe.
* `actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)`: Modifica un producto existente.

### `app.py`

Archivo principal que permite interactuar con las funciones del módulo `servicios.py`.

## Requisitos

* Python 3 instalado

## Ejecución

Ejecutar en terminal desde la carpeta del proyecto:

```
python app.py
```

## Notas

Los productos solo se almacenan en memoria. No se guardan en archivos.

```

---

Si necesitas que incluya el código completo dentro del README.md, también lo puedo agregar. ¿Lo deseas?
```
