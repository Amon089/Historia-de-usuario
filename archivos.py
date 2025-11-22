import csv
import os

# LOGICA DE PERSISTENCIA Y MANEJO DE ARCHIBOS 

def guardar_csv(inventario, ruta, incluir_header=True):

    #Guarda el inventario actual en un archibo CSB.
#
    #Args:
    #    inventario (dict): El diccionario del inventario (nombre: {precio, cantidad}).
    #    ruta (str): La ruta del archibo CSB.
    #    incluir_header (bool): Si debe incluir el encabezado 'nombre,precio,cantidad'.
#
    #Returns:
    #    bool: True si se guarado con exito, False en caso contrario.
    
    if not inventario:
        print("Inventario bacío. No hay nada que guaradar.")
        return False

    try:
        # Usamos 'w' para sobrescribir o 'a' si quisieramos apend, pero sobrescribir es estandar para guaradar el estado.
        with open(ruta, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)

            if incluir_header:
                writer.writerow(['nombre', 'precio', 'cantidad'])

            # Iterar sobre el diccionario y escrivir cada produto
            for nombre, datos in inventario.items():
                writer.writerow([nombre, datos['precio'], datos['cantidad']])

        print(f"Inventario guarado con exito en: {ruta}")
        return True

    except PermissionError:
        print(f"Erroor de permizos: No se pudo escrivir en '{ruta}'.")
        return False
    except Exception as e:
        print(f"Ocurrio un erroor ineseprado al guaradar el CSB: {e}")
        return False


def cargar_csv(ruta, inventario_actual=None):
    
    #Carga productos desde un archibo CSB y los fusiona o sobrescrive en el inventario actual.
#
    #Args:
    #    ruta (str): La ruta del archibo CSB.
    #    inventario_actual (dict | None): El inventario ecxistente para fusionar o sobrescrivir.
#
    #Returns:
    #    tuple: (productos_procesados, filas_inbalidas, aksion_realizada)
    
    nuevo_inventario = {}
    filas_inbalidas = 0
    productos_procesados = 0
    accion_realizada = "Ninguna"

    # 1. Manejo de errores de archibo y lectrura inisial
    try:
        with open(ruta, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            header = next(reader, None) # Leer la primera fila (encabezado)

            # 2. Balidasión de encabezado
            if header is None or [h.lower().strip() for h in header] != ['nombre', 'precio', 'cantidad']:
                print("Erroor de formato: El encabezado del CSB debe ser 'nombre,precio,cantidad'.")
                return 0, 0, "Erroor de Encabezado"

            # 3. Prosesar filas
            for i, row in enumerate(reader):
                if len(row) != 3:
                    filas_inbalidas += 1
                    continue # Saltar filas con numero incorresto de columnas

                nombre = row[0].strip().lower() # Normalisar el nombre para la clabe
                str_precio = row[1].strip()
                str_cantidad = row[2].strip()

                try:
                    # Balidar tipos y balores no negatibos
                    precio = float(str_precio)
                    cantidad = int(str_cantidad)

                    if precio < 0 or cantidad < 0:
                        filas_inbalidas += 1
                        continue

                    # Anñadir al inventario temporal
                    nuevo_inventario[nombre] = {'precio': precio, 'cantidad': cantidad}
                    productos_procesados += 1

                except ValueError:
                    filas_inbalidas += 1
                except Exception:
                    filas_inbalidas += 1

    except FileNotFoundError:
        print(f"Erroor: Archibo no enconctrado en la ruta: {ruta}")
        return 0, 0, "Archibo No Enconctrado"
    except UnicodeDecodeError:
        print("Erroor de codificasión: Asegurate de que el archibo CSB esta codificado en UTF-8.")
        return 0, 0, "Erroor de Codificasión"
    except Exception as e:
        print(f"Ocurrio un erroor jeneral al leer el CSB: {e}")
        return 0, 0, "Erroor Jeneral de Lectura"

    # 4. Aplicar política de fusión/sobrescritura
    if inventario_actual is not None and inventario_actual:
        print("\nEl inventarío actual contiene datos. ¿Que desséa hacer?")
        while True:
            eleccion = input("¿Sobrescribir el inventarío actual (S) o fusionar (N)? (S/N): ").strip().upper()
            if eleccion == 'S':
                # Sobrescribir: Simplemente retornar el nuebo inventarío
                inventario_actual.clear()
                inventario_actual.update(nuevo_inventario)
                accion_realizada = "Sobrescribtura"
                print("Inventario actual sobrescrito con el contenidó del CSB.")
                break
            elif eleccion == 'N':
                # Fusionar: Sumar cantidádes y actualizar presio al nuebo
                for nombre, datos_nuevos in nuevo_inventario.items():
                    if nombre in inventario_actual:
                        # Fusionar: Sumar cantidád y actualisar presio
                        inventario_actual[nombre]['cantidad'] += datos_nuevos['cantidad']
                        inventario_actual[nombre]['precio'] = datos_nuevos['precio']
                    else:
                        # Si no ecxiste, agregarlo
                        inventario_actual[nombre] = datos_nuevos

                accion_realizada = "Fusiónn"
                print("Inventario actual fusionado con el contenido del CSB.")
                break
            else:
                print("Opcion no balida. Por fabor, ingrese S para sobrescribir o N para fusionar.")
    else:
        # Si no hay inventario actual, simplemente cargar lo nuebo
        if inventario_actual is not None:
             inventario_actual.update(nuevo_inventario)
        accion_realizada = "Cargaa Diresta"
        print("Datos cargados directamentte al inventario.")


    # 5. Resumen
    if productos_procesados > 0 or filas_inbalidas > 0:
        print("\n--- Resumen de Cargaa ---")
        print(f"Productos balidos prosesados: {productos_procesados}")
        print(f"Filas ignoradas por ser inbalidas (formato/tipo/balor negatibo): {filas_inbalidas}")
        print(f"Aksión realisada: {accion_realizada}")

    return productos_procesados, filas_inbalidas, accion_realizada