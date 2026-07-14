peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',
    False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',
    False]
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3]
}

def cupos_genero(genero):
    for pelicula in peliculas:
        if peliculas[pelicula][1] == genero.lower():
            total = 0
            total += cartelera[pelicula][1]
    print(f"El total de cupos disponibles es: {total}")

def busqueda_precio(p_min,p_max):
    lista = []
    for i in cartelera:
        if p_min <= cartelera[i][0] <= p_max and cartelera[i][1] > 0:
            codigo = i
            nombre = peliculas[i][0]
            elemento = codigo + "--" +nombre
            lista.append(elemento)
    if len(lista) > 0:
        print(f"Las peliculas encontradas son: {lista}")
    else:
        print("No hay películas en ese rango de precios")
        
def buscar_codigo(codigo):
    for i in cartelera:
        if i == codigo.upper():
            return True 
    return False

def actualizar_precio(codigo,nuevo_precio):
    cartelera[codigo][0] = nuevo_precio
    print("Precio actualizado")

def validar_codigo(codigo):
    if codigo in peliculas or codigo == "":
        return False
    else:
        return True
def validar_titulo(titulo):
    if titulo == "":
        return False 
    else:
        return True
def validar_genero(genero):
    if genero == "":
        return False
    else:
        return True
def validar_duracion(duracion):
    if duracion < 0:
        return False
    else:
        return True 
def validar_clasificacion(clasificacion):
    if clasificacion != "A" or clasificacion != "B" or clasificacion != "C":
        return False 
    else:
        return True
def validar_idioma(idioma):
    if idioma == "":
        return False
    else:
        return True
def validar_es3d(es_3d):
    if es_3d != "s" or es_3d != "n":
        return False 
    else:
        return True 
def validar_precio(precio):
    if precio < 0:
        return False
    else:
        return True 
def validar_cupos(cupos):
    if cupos < 0:
        return False
    else:
        return True
def agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos):
    lista1 = []
    lista2 = []
    codigo = validar_codigo(codigo)
    if codigo == False:
        return
    titulo = validar_titulo(titulo)
    if titulo == False:
        return 
    genero = validar_genero(genero)
    if genero == False:
        return 
    duracion = validar_duracion(duracion)
    if duracion == False:
        return 
    clasificacion = validar_clasificacion(clasificacion)
    if clasificacion == False:
        return 
    idioma = validar_idioma(idioma)
    if idioma == False:
        return 
    es_3d = validar_es3d(es_3d)
    if es_3d == False:
        return 
    precio = validar_precio(precio)
    if precio == False:
        return 
    cupos = validar_cupos(cupos)
    if cupos == False:
        return
    lista1.append(titulo)
    lista1.append(genero)
    lista1.append(duracion)
    lista1.append(clasificacion)
    lista1.append(idioma)
    lista1.append(es_3d)
    pelicula = {codigo,lista1}
    peliculas = peliculas[pelicula]

    lista2.append(precio)
    lista2.append(cupos)
    cartelera_nueva = {codigo,lista2}
    cartelera = cartelera[cartelera_nueva]
    print("Pelicula agregada exitosamente")

def leer_opcion():
    try:
        opcion = int(input("Ingrese una opción ( 1 o 6 ): "))
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida")
    except ValueError:
        print("Debe seleccionar una opción válida")

def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

opcion = 0

while opcion != 6:
    menu()
    opcion = leer_opcion()
    if opcion == 1:
        genero = input("Ingrese el nombre del genero: ")
        cupos_genero(genero)
    elif opcion == 2:
        p_min = 0
        p_max = 0
        while p_min == 0 and p_max == 0:
            try:
                p_min = int(input("Ingrese un precio minimo: "))
                p_max = int(input("Ingrese un precio maximo: "))
                if 0 <= p_min <= p_max:
                    busqueda_precio(p_min,p_max)
                else:
                    print("Debe ingresar valores válidos")
                
            except ValueError:
                print("Debe ingresar valores enteros")
    elif opcion == 3:
        respuesta = "s"
        while respuesta != "n":
            try:
                    
                codigo = input("Ingrese el codigo de la pelicula: ")
                nuevo_precio = int(input("Ingrese el nuevo precio: "))
                if buscar_codigo(codigo) == True:
                    actualizar_precio(codigo,nuevo_precio)
                else:
                    print("El codigo no existe")
                respuesta = input("¿Desea actualizar otro precio (s/n)?").lower()
            except ValueError:
                print("Debe ingresar valores válidos")
    elif opcion == 4:
        codigo = input("Ingrese codigo de pelicula: ")
        titulo = input("Ingrese el titulo: ")
        genero = input("Ingresa genero: ")
        duracion = int(input("Ingresa duracion (minutos): "))
        clasificacion = input("Ingresa clasificacion: ")
        idioma = input("Ingresa idioma: ")
        es_3d = input("¿Es 3D? (s/n): ")
        precio = int(input("Ingrese precio: "))
        cupos = int(input("Ingrese cupos: "))
        agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos)
    elif opcion == 5:
        print("5")
    elif opcion == 6:
        print("Programa finalizado.")



