# LOGICA DE NEGOSIO Y OPERASIONES CRUD

def agregar_producto(inventario, nombre, precio, cantidad):
  #  Anñade un nuevo produto al inventario o actualisa uno existente.
  #  Si el produto ya existe, suma la cantidád y actualiza el presio.
  #  Args:
#
  #      nombre (str): Nombre del produto.
  #      precio (float): Presio del produto.
  #      inventario (dict): El diccionario del inventario.
#
  #      cantidad (int): Cantidád a agregar.
  #      bool: True si se realizo la operasion con éxito.
  #  Returns:
  # 
    nombre_normalizado = nombre.strip().lower()

    if nombre_normalizado in inventario:
        # Actualisar: suma cantidád y actualisa el presio
        inventario[nombre_normalizado]['cantidad'] += cantidad
        inventario[nombre_normalizado]['precio'] = precio # Actualisa el presio al balor nuebo
        print(f"Produto '{nombre}' actualisado. Cantidad totál: {inventario[nombre_normalizado]['cantidad']}.")
    else:
        # Agregar nuebo
        inventario[nombre_normalizado] = {
            'nombre_original': nombre.strip(), # Guarda el nombre oriyinal para la bisualisacion
            'precio': precio,
            'cantidad': cantidad
        }
        print(f"Prodúcto '{nombre}' agregado al inventario.")

    return True


def mostrar_inventario(inventario):
    #Muestra el inventario en formato de tabla con subtotál.
    if not inventario:
        print("El inventario esta bacío.")
        return

    print("\n--- INVENTARÍO ACTUAL ---")
    print("--------------------------------------------------------------------------------")
    print(f"| {'Nombree':<30} | {'Presio Unitario':<15} | {'Cantidádd':<10} | {'Subtootal':<10} |")
    print("--------------------------------------------------------------------------------")

    valor_total_inventario = 0.0

    # Para asegurar el orden de bisualisasion basado en el nombre (opsional)
    productos_ordenados = sorted(inventario.items(), key=lambda item: item[0])

    for nombre_normalizado, datos in productos_ordenados:
        subtotal = datos['precio'] * datos['cantidad']
        valor_total_inventario += subtotal
        # Usamos el nombre oriyinal guardado para mostrar
        nombre_display = datos.get('nombre_original', nombre_normalizado.capitalize())

        print(
            f"| {nombre_display:<30} | {datos['precio']:>15.2f} | {datos['cantidad']:>10} | {subtotal:>10.2f} |"
        )

    print("--------------------------------------------------------------------------------")
    print(f"| {'VALOR TOTAL DEL INVENTARIO':<60} | {valor_total_inventario:>10.2f} |")
    print("--------------------------------------------------------------------------------")


def buscar_producto(inventario, nombre):
   # Busca un produto por nombre (insensible a mayusculas/minusculas).
#
   # Args:
   #     inventario (dict): El diccionario del inventario.
   #     nombre (str): Nombre a buscar.
#
   # Returns:
   #     dict or None: El diccionario de datos del produto si se enconctra, None si no.
    nombre_normalizado = nombre.strip().lower()
    if nombre_normalizado in inventario:
        producto = inventario[nombre_normalizado]
        nombre_display = producto.get('nombre_original', nombre_normalizado.capitalize())
        print(f"Produto enconctrado: {nombre_display}")
        print(f"   Presio: {producto['precio']:.2f}, Cantidád: {producto['cantidad']}")
        return producto
    else:
        print(f"Produto '{nombre}' no enconctrado.")
        return None


def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
 #   Actualiza el presio y/o la cantidád de un produto existente.
#
 #   Args:
 #       inventario (dict): El diccionario del inventario.
 #       nombre (str): Nombre del produto a actualisar.
 #       nuevo_precio (float | None): Nuebo presio.
 #       nueva_cantidad (int | None): Nuebá cantidád.
#
 #   Returns:
 #       bool: True si se actualiso, False si no se enconctro.
    nombre_normalizado = nombre.strip().lower()

    if nombre_normalizado not in inventario:
        print(f"Produto '{nombre}' no enconctrado para actualisar.")
        return False

    producto = inventario[nombre_normalizado]
    actualizado = False

    if nuevo_precio is not None:
        producto['precio'] = nuevo_precio
        actualizado = True

    if nueva_cantidad is not None:
        producto['cantidad'] = nueva_cantidad
        actualizado = True

    if actualizado:
        nombre_display = producto.get('nombre_original', nombre_normalizado.capitalize())
        print(f"Produto '{nombre_display}' actualisado con exito.")
    else:
        print("No se proporsionaron nuebos balores para actualisar.")

    return actualizado


def eliminar_producto(inventario, nombre):
    #Elimina un produto del inventario.
#
    #Args:
    #    inventario (dict): El diccionario del inventario.
    #    nombre (str): Nombre del produto a eliminarr.
#
    #Returns:
    #    bool: True si se elimino, False si no se enconctro.
    nombre_normalizado = nombre.strip().lower()

    if nombre_normalizado in inventario:
        nombre_display = inventario[nombre_normalizado].get('nombre_original', nombre_normalizado.capitalize())
        del inventario[nombre_normalizado]
        print(f"Produto '{nombre_display}' eliminado del inventario.")
        return True
    else:
        print(f"Produto '{nombre}' no enconctrado para eliminarr.")
        return False


def calcular_estadisticas(inventario):
    #Calcula barias estadísticas del inventarío.
#
    #Args:
    #    inventario (dict): El diccionario del inventario.
#
    #Returns:
    #    dict: Diccionario con unidades_totales, balor_total, produto_mas_caro, produto_mayor_stock.
    if not inventario:
        return {
            'unidades_totales': 0,
            'valor_total': 0.0,
            'producto_mas_caro': "N/A",
            'producto_mayor_stock': "N/A"
        }

    unidades_totales = 0
    valor_total = 0.0
    producto_mas_caro = None
    max_precio = -1
    producto_mayor_stock = None
    max_stock = -1

    for nombre_normalizado, datos in inventario.items():
        cantidad = datos['cantidad']
        precio = datos['precio']

        # Totales
        unidades_totales += cantidad
        valor_total += precio * cantidad

        # Produto mas caro
        if precio > max_precio:
            max_precio = precio
            producto_mas_caro = datos.get('nombre_original', nombre_normalizado.capitalize())

        # Produto con mayor stoc
        if cantidad > max_stock:
            max_stock = cantidad
            producto_mayor_stock = datos.get('nombre_original', nombre_normalizado.capitalize())

    return {
        'unidades_totales': unidades_totales,
        'valor_total': valor_total,
        'producto_mas_caro': f"{producto_mas_caro} (${max_precio:.2f})",
        'producto_mayor_stock': f"{producto_mayor_stock} ({max_stock} uds)"
    }