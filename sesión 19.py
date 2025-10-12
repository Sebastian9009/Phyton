# -*- coding: utf-8 -*-
"""
Created on Thu Aug 21 20:04:03 2025

@author: ANGIO USUARIO
"""
def calculadora():
    print("--- Calculadora Python ---")
    print("1. Para operacion con numeros enteros")
    print("2. Para operacion con numeros con decimales")
    
    clase = input("Ingresa la opcion: (1/2/): ")

    if clase == '1':
        try:
            num1 = int(input("Ingrese el Primer Numero Entero: "))
            num2 = int(input("Ingrese el Segundo Numero Entero: "))
        except ValueError:
            print("Error: Por favor, ingrese numeros enteros validos")
             
        
    elif clase == '2': 
        try: 
            num1 = float(input("Ingrese el Primer Numero Decimal: "))
            num2 = float(input("Ingrese el Segundo Numero Decimal: "))
        except ValueError:
            print("Error: Por favor, ingrese números decimales válidos.")
        
    
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    opcion = input("Selecciona una opción para la operacion (1/2/3/4/5): ")

   
    if opcion == '1':
            print(f"{num1} + {num2} = {num1 + num2}")
    elif opcion == '2':
            print(f"{num1} - {num2} = {num1 - num2}")
    elif opcion == '3':
            print(f"{num1} * {num2} = {num1 * num2}")
    elif opcion == '4':
            if num2 == 0:
                print("Error: No se puede dividir por cero.")
            else:
                print(f"{num1} / {num2} = {num1 / num2}")
    elif opcion == '5':
        print("Saliendo de la calculadora. ¡Adiós!")
    else:
        print("Opción no válida. Por favor, elige una opción del 1 al 5.")

def es_par():
    try:
        num = int(input("Ingrese el numero para saber si es par: "))
    except ValueError: print("Entrada Invalida, Por favor ingrese numeros enteros.")
        

    if num % 2 == 0:
        print(f"el numero {num} es par.")
    else:
        print(f"el numero {num} es impar.")
        

def cuadrado():
    numeros_cuadrados = []
    try:
        cantidad = int(input("Cuantos numeros desea agregar a la lista para imprimir su cuadrados: (max 5)."))
    except ValueError:
        print("Error: Debe ingresar un número entero válido para la cantidad.")        
    
    if cantidad > 5 or cantidad <= 0:
            print("Error: La cantidad debe ser un número entre 1 y 5.")
            return
    for i in range(cantidad):
        while True: 
            try:
                numero = int(input(f"Ingrese el numero {i+1}:  "))
                cuadrado = numero ** 2
                numeros_cuadrados.append(cuadrado)
                break
            except ValueError:
                print ("ERROR: Debe ingresar un numero entero valido.")
    print("Los cuadrados de los numeros ingresados son: ")
    print(numeros_cuadrados)

def lista():
    frutas = ["Pera","manzana","uva","Banano"]
    print(f"Lista de frutas, actualmente hay {len(frutas)}")
    nueva = input("Ingrese el nombre de la fruta que desea agregar a la lista: ").strip()
    frutas.append(nueva)
    for fruta in frutas:
        print(fruta)
    
def diccionario():
    libro = {
        "Titulo":"", 
        "Autor":"",
        "Año":"0"
        }
    libro["Genero"]=""

    libro["Titulo"]=input("Ingrese el titulo del Libro: ")
    libro["Autor"]=input("Ingrese el nombre del autor: ")
    libro["Año"]=int(input("Ingrese el año del libro: "))
    libro["Genero"]=input("Ingrese el genero del libro: ")
    print(libro)
    cambiar = input("Desea cambiar los datos (si / no): ")
    if cambiar == "si" or cambiar == "SI" or cambiar == "Si":
        libro["Titulo"]=input("Ingrese el titulo del Libro: ")
        libro["Autor"]=input("Ingrese el nombre del autor: ")
        libro["Año"]=int(input("Ingrese el año del libro: "))
        libro["Genero"]=input("Ingrese el genero del libro: ")
        print(libro)
    else:
        print("\nNo se realizarán cambios. Gracias.")
        
def adivinanza(): 
    import random #
    secreto = random.randint(1,10)
    print("--- ¡BIENVENIDO AL JUEGO DE ADIVINANZA! ---")
    print("Estoy pensando en un número entre 1 y 10.")
    intento = int(input("Adivina el número: "))
    if intento == secreto:
        print("Lo adivinaste")
    else: print(f"El numero era {secreto} ")
        
def menu():
    
    while True:
        print("\n=======================================")
        print("          MENÚ DE FUNCIONES 🚀         ")
        print("=======================================")
        print("1. Calculadora Básica")
        print("2. Verificar si un número es Par/Impar")
        print("3. Calcular Cuadrado de Números (Lista)")
        print("4. Lista de Frutas")
        print("5. Diccionario (Libro)")
        print("6. Juego de Adivinanza")
        print("7. Salir")
        print("=======================================")
        
        opcion = input("Selecciona una opción (1-7): ").strip()
        
        if opcion == '1':
            calculadora()
        elif opcion == '2':
            es_par()
        elif opcion == '3':
            cuadrado()
        elif opcion == '4':
            lista()
        elif opcion == '5':
            diccionario()
        elif opcion == '6':
            adivinanza()
        elif opcion == '7':
            print("\n👋 ¡Gracias por usar el menú! Adiós.")
            break
        else:
            print("\n❌ Opción no válida. Por favor, elige un número del 1 al 7.")

menu()
