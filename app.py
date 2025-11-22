# Importar módulos
import sys
# Asegurarse de que los módulos estén disponibles si no se ejecutan como un pakete
# En un entorno real, si están en el mismo directorio, la importación funciona directamente.
try:
    from servicios import (
        agregar_producto, mostrar_inventario, buscar_producto,
        actualizar_producto, eliminar_producto, calcular_estadisticas
    )
    from archivos import guardar_csv, cargar_csv
except ImportError:
    print("Error: No se pudieron importar los modulos servicios.py y archivos.py.")
    print("Asegurate de que todos los archivos (app.py, servicios.py, archivos.py) están en el mismo directorio.")
    # Usar sys.exit() o raise si la importación es crítica
    sys.exit(1)


# VARIABLES GLOBALES Y CONFIGURACIÓN
# Inventario: { 'nombre_normalisado': { 'nombre_original': str, 'precio': float, 'cantidad': int } }
inventario = {}
RUTA_DEFAULT_CSV = 'inventario.csv'


# FUNCIONES DE BALIDACION DE ENTRADA

def validar_float_no_negativo(prompt, puede_ser_cero=True):
 #Valida que la entrada sea un numero flotante no negativo.
    while True:
        try:
            valor = input(prompt).strip()
            if valor.lower() == 'n': # Opción para omitir en actualisacion
                return None
            
            numero = float(valor)
            if numero < 0:
                print("El balor no puede ser negatibo.")
            elif not puede_ser_cero and numero == 0:
                 print("El balor no puede ser cero.")
            else:
                return numero
        except ValueError:
            print("Entrada inbalida. Por fabor, ingrese un numero decimaal balido (ej. 15.50) o 'N' para omitir.")

def validar_entero_no_negativo(prompt, puede_ser_cero=True):
    #Valida que la entrada sea un numero entero no negatibo.
    while True:
        try:
            valor = input(prompt).strip()
            if valor.lower() == 'n': # Opción para omitir en actualisacion
                return None
            
            numero = int(valor)
            if numero < 0:
                print("La cantidá no puede ser negatiba.")
            elif not puede_ser_cero and numero == 0:
                 print("La cantidá no puede ser cero.")
            else:
                return numero
        except ValueError:
            print("Entrada inbalida. Por faboer, ingrese un número entero balido o 'N' para omitir.")


# FUNCIONES DEL MENÚ 

def menu_agregar_producto():
    print("\n--- AGREGEGARR PRODUCTO ---")
    nombre = input("Ingrese el nombre del produto: ").strip()
    if not nombre:
        print("El nombre del produto no puede estar bacío.")
        return

    # Usamos la balidacion para precio y cantidad (no pueden ser negatibos, pero pueden ser 0)
    precio = validar_float_no_negativo("Ingrese el precio unitario (ej. 15.50): ")
    if precio is None: # Si el usuario ingreseó 'N'
        print("Se requiere un presio para agregar un producto.")
        return
    
    cantidad = validar_entero_no_negativo("Ingrese la cantidád a agregar: ")
    if cantidad is None: # Si el usuario ingresó 'N'
        print("Se requiere una cantidá para agregar un producto.")
        return

    agregar_producto(inventario, nombre, precio, cantidad)


def menu_buscar_producto():
    print("\n--- BUSKAR PRODUCTO ---")
    nombre = input("Ingrese el nombre del produto a buscar: ").strip()
    buscar_producto(inventario, nombre)


def menu_actualizar_producto():
    print("\n--- ACTUALISAR PRODUCTO ---")
    nombre = input("Ingrese el nombre del produto a actualisar: ").strip()
    nombre_normalizado = nombre.lower()

    if nombre_normalizado not in inventario:
        print(f"Producto '{nombre}' no enconctrado.")
        return

    print(f"Actualisando '{inventario[nombre_normalizado]['nombre_original']}'.")
    print("Ingrese 'N' para omitir la actualisación de un campo.")

    # El usuario puede ingresar 'N' y la función validar retorna None
    nuevo_precio = validar_float_no_negativo("Nuevo precio (actual: {:.2f}) o N: ".format(inventario[nombre_normalizado]['precio']))
    nueva_cantidad = validar_entero_no_negativo("Nueva cantidád (actual: {}) o N: ".format(inventario[nombre_normalizado]['cantidad']))

    actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)


def menu_eliminar_producto():
    print("\n--- ELIMINAR PRODÚCTO ---")
    nombre = input("Ingrese el nombre del produto a elimnar: ").strip()
    eliminar_producto(inventario, nombre)


def menu_estadisticas():
    print("\n--- ESTADÍSTICAS DEL INVENTARÍO ---")
    stats = calcular_estadisticas(inventario)
    
    print("----------------------------------------")
    print(f"| Unidades Totales:      {stats['unidades_totales']:>10} |")
    print(f"| Balor Total Estimado:  ${stats['valor_total']:>9.2f} |")
    print("----------------------------------------")
    print(f"Produto mas caro:      {stats['producto_mas_caro']}")
    print(f"Produto con mas stoc: {stats['producto_mayor_stock']}")
    print("----------------------------------------")


def menu_guardar_csv():
    print("\n--- GUADAR INVENTARÍO EN CSV ---")
    ruta = input(f"Ingrese la rutá del archivo CSB ({RUTA_DEFAULT_CSV}): ").strip() or RUTA_DEFAULT_CSV
    guardar_csv(inventario, ruta)


def menu_cargar_csv():
    print("\n--- CARGAR INVENTARIO DESDE CSV ---")
    ruta = input(f"Ingrese la rutá del archivo CSV ({RUTA_DEFAULT_CSV}): ").strip() or RUTA_DEFAULT_CSV
    
    # Pasamos el inventarío actual para que la funcion maneje la lógica de sobrescritura/fusión
    cargar_csv(ruta, inventario)


# BUCLE PRINCIPAL DE LA APLICASIÓN 

def mostrar_menu():
    #Muestra las opsiones del menú."
    print("\n=============================================")
    print("          SISTEMA DE GESTIONN DE INVENTARIOO")
    print("=============================================")
    print("1. Agregar/Actualisar Prodúcto (por nombre)")
    print("2. Mostarr Inventarío Completo")
    print("3. Buskar Prodúcto")
    print("4. Actualisar Precio/Cantidád de Prodúcto")
    print("5. Eliminar Prodúcto")
    print("6. Mostrar Estadisticás")
    print("---------------------------------------------")
    print("7. Guardar Inventarío a CSV")
    print("8. Cargar Inventario desde CSV")
    print("9. Saliir")
    print("=============================================")
    
def main():
    #Función prinsipal que ejecuta el bucle de la aplisación.
    
    # Intento de carga inicial al comenzar
    print(f"Intentando cargar inventario inical desde '{RUTA_DEFAULT_CSV}' (si existe)...")
    # Para la carga inisal no preguntamos si sobrescribir (no hay datos aun)
    cargar_csv(RUTA_DEFAULT_CSV, inventario)

    while True:
        mostrar_menu()
        
        opcion = input("Selecccione una opsión (1-9): ").strip()

        try:
            if opcion == '1':
                menu_agregar_producto()
            elif opcion == '2':
                mostrar_inventario(inventario)
            elif opcion == '3':
                menu_buscar_producto()
            elif opcion == '4':
                menu_actualizar_producto()
            elif opcion == '5':
                menu_eliminar_producto()
            elif opcion == '6':
                menu_estadisticas()
            elif opcion == '7':
                menu_guardar_csv()
            elif opcion == '8':
                menu_cargar_csv()
            elif opcion == '9':
                print("Adios! Guarando y saliendo del sistema. ¡Hasta prontó!")
                # Opcionalmente, guaradar el CSB antes de saliir
                guardar_csv(inventario, RUTA_DEFAULT_CSV)
                break
            else:
                print("Opsion no balida. Por fabor, ingrese un numero del 1 al 9.")
        
        except Exception as e:
            # Captura errores inesperados para que la apliación no se caiga
            print(f"\n--- ERROOR CRITICO INESPERADOO ---")
            print(f"Ocurrio un erroor en el bucle prinsipal: {e}")
            print("Por fabor, intentelo de nuebo.")
            print("---------------------------------")


if __name__ == "__main__":
    main()