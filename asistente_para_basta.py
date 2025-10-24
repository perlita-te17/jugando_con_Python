#import random #nos va a importar toda la libreria
from random import choice 
from time import sleep

#Lista de las categorias que debemos adivinar en el juego
categorias = ["Nombre", "Fruta", "lugar", "Animal"]
puntosTotales = 0
contadorRondas = 0
"""
     1. Eleguir la letra para jugar
     2. Mostrar categorias
     3. Preguntar los valores de las categorias
     4. Preguntar puntos 
     5. Sumar a totales
     6. Preguntar si quieres seguir juganto
"""
def mostrar_menu():
    print("\nSelecciona una categoria:")
    print("1. Nombre")
    print("2. Fruta")
    print("3. Lugar")
    print("4. Animal")
    print("5. continuar normal")
while True:
                 
    contadorRondas += 1
    #Eleguir una letra random del abecedario
    letra = choice("abcdefghijklmnñopqrstuvwxyz")
    print(f"\n ¡Comienza la ronda {contadorRondas},con la letra: {letra.upper()}!")
    print("Categorias: "," ,".join(categorias))

    print("Pensando....")
    mostrar_menu()
    opcion = input("Ingresa tu eleccion")
    if opcion == "1":
        opcion=input(f"\nCon la letra {letra}, introduce Nombre: ")
            palabras["Nombre"]= opcion
            continue
        
    elif opcion == "2" :
        print("Fruta")
    elif opcion == "3" :
        print("Lugar")
    elif opcion == "4" :
        print("Animal")
    else:
        sleep(3)


   


    palabras = {} #diccionario para almacenar las palabras que ingrese el usuario por
    for categoria in categorias:
        palabra =  input(f"\nCon la letra {letra.upper()},intoduce {categoria}:")
        palabras[categoria] = palabra

    print("\nTus entradas fueron ")
    for categoria, palabra in palabras.items():
        print(f"{categoria} --> {palabra.capitalize()}")


    sleep(3)
    print("\n--Ingresa tus puntos por categoria--")
    puntosRonda = 0
    for categoria in categorias:
        puntosCategoria = input(f"puntos obtenidos en {categoria}:")
        if puntosCategoria == "" or puntosCategoria.isalpha():
            puntosCategoria = 0
        else:
            puntosRonda += int(puntosCategoria)
    print(f"\nPuntos Ronda:{puntosRonda}")
    puntosTotales += puntosRonda

    sleep(5)
    system("cls") #Windos system(cls)
                   
    continuar = input("\n Quieres seguir jugando? (s/n)")
    if continuar.lower() != "s" :
        break

print("\nPuntos Totales: ", puntosTotales)
print("¡Adios!")
#AGREGAR FUNCIONALIDAD PARA QUE EL USUARIO SELECIONE CON UN MENÚ QUÉ
    # CATEGORÍA QUIERE IR LLENANDO, DE MANERA QUE SI SE LE OCURRE
    # PRIMERO EL ANIMAL, PUEDA LLEGAR PRIMERO ESA CATEGORÍA Y LUEGO EL RESTO
    # INDAGA SOBRE LA PALABRA RESERVADA CONTINUE QUE SIRVE EN ESTRUCTURAS
    # COMO IF, ELIF ELSE Y OTRAS
    #AGREGAR LA FUNCIONALIDAD DE IR ELIMNANDO LAS LETRAS QUE VAYAN SALIENDO
    # EN EL JUEGO PARA NO REPETIRLAS EN DIFERENTES RONDAS


