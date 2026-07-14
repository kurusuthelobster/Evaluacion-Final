peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neon', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficcion', 132, 'B', 'Ingles', False],
}
cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}

def leer_opcion():
    opcion_valida = False
    while opcion_valida == False:
        try:
            opcion = int(input("Ingrese opción: "))
            if opcion >= 1 and opcion <= 6:
                opcion_valida = True
            else:
                print("Debe seleccionar una opción válida") 
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcion
def cupos_genero(peliculas, cartelera, genero_buscado):
    total_cupos = 0
    for codigo in peliculas:
        genero_pelicula = peliculas[codigo][1]
        if genero_pelicula.lower() == genero_buscado.lower():
            cupos = cartelera[codigo][1]
            total_cupos = total_cupos + cupos
    print("El total de cupos disponibles es: " + str(total_cupos))
def busqueda_precio(cartelera, peliculas, p_min, p_max):
    resultados = []
    for codigo in cartelera:
        precio = cartelera[codigo][0]
        cupos = cartelera[codigo][1]
        if precio >= p_min and precio <= p_max:
            if cupos != 0:
                titulo = peliculas[codigo][0]
                texto = titulo + "--" + codigo
                resultados.append(texto)
    
    if len(resultados) == 0:
        print("No hay películas en ese rango de precios.")
    else:
        resultados.sort()
        print("Las peliculas encontradas son: " + str(resultados))
def buscar_codigo(diccionario, codigo_buscado):
    existe = False
    for codigo in diccionario:
        if codigo.lower() == codigo_buscado.lower():
            existe = True
    return existe
def actualizar_precio(cartelera, codigo, nuevo_precio):
    existe = buscar_codigo(cartelera, codigo)
    if existe == True:
        for cod in cartelera:
            if cod.lower() == codigo.lower():
                cartelera[cod][0] = nuevo_precio
        return True
    else:
        return False
def validar_codigo(peliculas, codigo):
    if codigo == "" or codigo == " ":
        return False
    existe = buscar_codigo(peliculas, codigo)
    if existe == True:
        return False
    return True
def validar_titulo(titulo):
    if titulo == "" or titulo == " ":
        return False
    return True
def validar_genero(genero):
    if genero == "" or genero == " ":
        return False
    return True
def validar_duracion(duracion):
    if duracion > 0:
        return True
    else:
        return False
def validar_clasificacion(clasificacion):
    if clasificacion == "A" or clasificacion == "B" or clasificacion == "C":
        return True
    else:
        return False
def validar_idioma(idioma):
    if idioma == "" or idioma == " ":
        return False
    return True
def validar_es_3d(es_3d):
    if es_3d == "s" or es_3d == "n" or es_3d == "S" or es_3d == "N":
        return True
    else:
        return False
def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False
def validar_cupos(cupos):
    if cupos >= 0:
        return True
    else:
        return False
def agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    es_3d_bool = False
    if es_3d == "s" or es_3d == "S":
        es_3d_bool = True
        
    peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d_bool]
    cartelera[codigo] = [precio, cupos]
    return True
def eliminar_pelicula(peliculas, cartelera, codigo):
    existe = buscar_codigo(peliculas, codigo)
    if existe == True:
        clave_real = ""
        for cod in peliculas:
            if cod.lower() == codigo.lower():
                clave_real = cod
        del peliculas[clave_real]
        del cartelera[clave_real]
        return True
    else:
        return False

opcion = 0
while opcion != 6:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por genero")
    print("2. Buscar por precio")
    print("3. Actualizar precio de pelicula")
    print("4. Agregar pelicula")
    print("5. Eliminar pelicula")
    print("6. Salir")
    opcion = leer_opcion()
    
    if opcion == 1:
        genero = input("Ingrese genero a consultar: ")
        cupos_genero(peliculas, cartelera, genero)
        
    elif opcion == 2:
        precios_validos = False
        while precios_validos == False:
            try:
                precio_minimo = int(input("Ingrese precio minimo: "))
                precio_maximo = int(input("Ingrese precio maximo: "))
                if precio_minimo <= 0:
                    print("¡Error! El precio minimo no puede ser menor o igual a cero.")
                elif precio_minimo > precio_maximo:
                    print("¡Error! El precio minimo debe ser menor al precio maximo.")
                else:
                    precios_validos = True
                    busqueda_precio(cartelera, peliculas, precio_minimo, precio_maximo)
            except ValueError:
                print("Debe ingresar valores enteros")
                
    elif opcion == 3:
        continuar = "s"
        while continuar == "s" or continuar == "S":
            codigo = input("Ingrese código de pelicula: ")
            precio_valido = False
            while precio_valido == False:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    precio_valido = True
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            resultado = actualizar_precio(cartelera, codigo, nuevo_precio)
            if resultado == True:
                print("Precio actualizado")
            else:
                print("El codigo no existe")
                
            continuar = input("¿Desea actualizar otro precio (s/n)?: ")
            
    elif opcion == 4:
        codigo = input("Ingrese codigo de pelicula: ")
        titulo = input("Ingrese titulo: ")
        genero = input("Ingrese genero: ")
        
        duracion_valida = False
        while duracion_valida == False:
            try:
                duracion = int(input("Ingrese duracion (minutos): "))
                duracion_valida = True
            except ValueError:
                print("Debe ingresar valores enteros")
                
        clasificacion = input("Ingrese clasificacion: ")
        idioma = input("Ingrese idioma: ")
        es_3d = input("¿Es 3D? (s/n): ")
        
        precio_valido = False
        while precio_valido == False:
            try:
                precio = int(input("Ingrese precio: "))
                precio_valido = True
            except ValueError:
                print("Debe ingresar valores enteros")
                
        cupos_validos = False
        while cupos_validos == False:
            try:
                cupos = int(input("Ingrese cupos: "))
                cupos_validos = True
            except ValueError:
                print("Debe ingresar valores enteros")
                
        if validar_codigo(peliculas, codigo) == True and validar_titulo(titulo) == True and validar_genero(genero) == True and validar_duracion(duracion) == True and validar_clasificacion(clasificacion) == True and validar_idioma(idioma) == True and validar_es_3d(es_3d) == True and validar_precio(precio) == True and validar_cupos(cupos) == True:
            agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos)
            print("Pelicula agregada")
        else:
            if validar_codigo(peliculas, codigo) == False:
                print("El codigo ya existe o es invalido")
            else:
                print("Error: Uno o más datos no cumplen con las validaciones.")
    elif opcion == 5:
        codigo = input("Ingrese codigo de pelicula: ")
        resultado = eliminar_pelicula(peliculas, cartelera, codigo)
        if resultado == True:
            print("Pelicula eliminada")
        else:
            print("El codigo no existe")
    elif opcion == 6:
        print("Programa finalizado.")