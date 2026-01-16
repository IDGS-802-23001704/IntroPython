import os

def saludar(nombre):
    '''Funcion que saluda a la persoa cuyo nombre se pasa como argumento'''
    return f"Hola, {nombre}!"

def sumar(a, b):
    '''Funcion que devuelve la sume de dos numeros'''
    return a+b
os.system("cls")
#saludar("Ana")
os.system("pause")

def main():
    os.system("cls")
    saludar("Juan")
    resultado_suma = sumar(5, 7)
    print("La suma de 5 y 7 es: ", resultado_suma)


if __name__ == "__main__":
    main()

''' practica2.py
    Crear programa que tenga menu con las siguientes opciones:
    1. Suma
    2. Resta
    3. Multiplicacion
    4. Division
    5. Salir
    Cada opcion debe ser una funcion diferente'''