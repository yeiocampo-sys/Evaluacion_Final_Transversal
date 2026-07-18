############################################
# DICCIONARIOS
############################################

prendas = {
    "S001": ["Polera Basica", "polera", "M", "negro", "algodon", True],
    "S002": ["Jeans Slim", "pantalon", "L", "azul", "denim", False],
    "S003": ["Chaqueta Urban", "chaqueta", "M", "gris", "poliester", True],
    "S004": ["Vestido Sol", "vestido", "S", "rojo", "lino", False],
    "S005": ["Poleron Cozy", "poleron", "XL", "verde", "algodon", True],
    "S006": ["Camisa Formal", "camisa", "M", "blanco", "algodon", False]
}

bodega = {
    "S001": [7990, 12],
    "S002": [19990, 0],
    "S003": [29990, 3],
    "S004": [24990, 6],
    "S005": [17990, 8],
    "S006": [14990, 2]
}

############################################
# FUNCIONES DE VALIDACIÓN
############################################

def validar_codigo(codigo):

    codigo = codigo.strip().upper()

    if codigo == "":
        return False

    if codigo in prendas:
        return False

    return True

def validar_nombre(nombre):

    if nombre.strip() == "":
        return False

    return True

def validar_categoria(categoria):

    if categoria.strip() == "":
        return False

    return True

def validar_talla(talla):

    if talla.strip() == "":
        return False

    return True

def validar_color(color):

    if color.strip() == "":
        return False

    return True

def validar_material(material):

    if material.strip() == "":
        return False

    return True

def validar_unisex(es_unisex):

    es_unisex = es_unisex.strip().lower()

    if es_unisex == "s" or es_unisex == "n":
        return True

    return False

def validar_precio(precio):

    if precio > 0:
        return True

    return False

def validar_unidades(unidades):

    if unidades >= 0:
        return True

    return False

############################################
# OPCIÓN 1
############################################

def unidades_categoria(categoria):

    total = 0

    categoria = categoria.strip().lower()


    for codigo in prendas:

        categoria_prenda = prendas[codigo][1].strip().lower()


        if categoria_prenda == categoria:

            total = total + bodega[codigo][1]


    print("El total de unidades disponibles es:", total)


############################################
# OPCIÓN 2
############################################

def busqueda_precio(p_min, p_max):

    lista_prendas = []


    for codigo in bodega:

        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]


        if precio >= p_min and precio <= p_max:


            if unidades > 0:

                nombre = prendas[codigo][0]

                texto = nombre + "--" + codigo

                lista_prendas.append(texto)

    lista_prendas.sort()


    if len(lista_prendas) == 0:

        print("No hay prendas en ese rango de precios.")

    else:

        print("Las prendas encontradas son:", lista_prendas)


############################################
# OPCIÓN 3
############################################

def actualizar_precio(codigo, nuevo_precio):

    codigo = codigo.strip().upper()


    if codigo not in bodega:

        return False

    bodega[codigo][0] = nuevo_precio

    return True

############################################
# OPCIÓN 4
############################################

def agregar_prenda(codigo, nombre, categoria, talla,
                   color, material, es_unisex,
                   precio, unidades):


    codigo = codigo.strip().upper()

    nombre = nombre.strip()

    categoria = categoria.strip().lower()

    talla = talla.strip().upper()

    color = color.strip().lower()

    material = material.strip().lower()


    if codigo in prendas:

        return False

    prendas[codigo] = [

        nombre,
        categoria,
        talla,
        color,
        material,
        es_unisex

    ]

    bodega[codigo] = [

        precio,
        unidades

    ]

    return True

############################################
# OPCIÓN 5
############################################

def eliminar_prenda(codigo):

    codigo = codigo.strip().upper()


    if codigo not in prendas:

        return False

    del prendas[codigo]

    del bodega[codigo]

    return True


############################################
# MENÚ
############################################

def mostrar_menu():

    print()

    print("========== MENÚ PRINCIPAL ==========")

    print("1. Unidades por categoría")

    print("2. Búsqueda de prendas por rango de precio")

    print("3. Actualizar precio de prenda")

    print("4. Agregar prenda")

    print("5. Eliminar prenda")

    print("6. Salir")

    print("====================================")


############################################
# CONVERSIÓN
############################################

def convertir_unisex(es_unisex):

    es_unisex = es_unisex.strip().lower()

    if es_unisex == "s":

        return True

    return False

############################################
# PROGRAMA PRINCIPAL
############################################

while True:

    mostrar_menu()

    opcion = input("Ingrese opción: ").strip()


    if opcion == "1":

        categoria = input("Ingrese categoría a consultar: ")

        unidades_categoria(categoria)

    elif opcion == "2":

        while True:

            try:

                precio_minimo = int(input("Ingrese precio mínimo: "))

                precio_maximo = int(input("Ingrese precio máximo: "))


                if precio_minimo < 0 or precio_maximo < 0:

                    print("Los precios deben ser mayores o iguales a cero.")


                elif precio_minimo > precio_maximo:

                    print("El precio mínimo no puede ser mayor que el máximo.")


                else:

                    break

            except ValueError:

                print("Debe ingresar valores enteros.")

        busqueda_precio(precio_minimo, precio_maximo)


    elif opcion == "3":

        while True:

            codigo = input("Ingrese código de la prenda: ").strip().upper()

            while True:

                try:

                    nuevo_precio = int(input("Ingrese nuevo precio: "))


                    if validar_precio(nuevo_precio):

                        break

                    else:

                        print("Precio inválido.")

                except ValueError:

                    print("Debe ingresar un número entero.")


            if actualizar_precio(codigo, nuevo_precio):

                print("Precio actualizado.")


            else:

                print("El código no existe.")

            respuesta = input(
                "¿Desea actualizar otro precio (s/n)?: "
            ).strip().lower()


            if respuesta == "n":

                break

    elif opcion == "4":


        codigo = input("Ingrese código: ").strip().upper()

        nombre = input("Ingrese nombre: ")

        categoria = input("Ingrese categoría: ")

        talla = input("Ingrese talla: ")

        color = input("Ingrese color: ")

        material = input("Ingrese material: ")

        es_unisex = input("¿Es unisex? (s/n): ")

        try:

            precio = int(input("Ingrese precio: "))

            unidades = int(input("Ingrese unidades: "))

        except ValueError:

            print("Debe ingresar un número entero.")

            continue


        if not validar_codigo(codigo):

            print("Código inválido o ya existe.")

        elif not validar_nombre(nombre):

            print("Nombre inválido.")

        elif not validar_categoria(categoria):

            print("Categoría inválida.")

        elif not validar_talla(talla):

            print("Talla inválida.")

        elif not validar_color(color):

            print("Color inválido.")

        elif not validar_material(material):

            print("Material inválido.")

        elif not validar_unisex(es_unisex):

            print("Debe ingresar s o n.")

        elif not validar_precio(precio):

            print("Precio inválido.")

        elif not validar_unidades(unidades):

            print("Unidades inválidas.")

        else:

            unisex = convertir_unisex(es_unisex)

            if agregar_prenda(
                codigo,
                nombre,
                categoria,
                talla,
                color,
                material,
                unisex,
                precio,
                unidades
            ):

                print("Prenda agregada.")

            else:

                print("El código ya existe.")

    elif opcion == "5":

        codigo = input("Ingrese código de la prenda: ")

        if eliminar_prenda(codigo):

            print("Prenda eliminada.")

        else:

            print("El código no existe.")

    elif opcion == "6":

        print("Programa finalizado.")

        break

    else:

        print("Debe seleccionar una opción válida.")