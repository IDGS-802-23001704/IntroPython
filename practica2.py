import os


def sumar(a, b):
    '''Funcion que devuelve la sume de dos numeros'''
    return a+b

def restar(a, b):
    '''Funcion que devuelve la resta de dos numeros'''
    return a-b

def multiplicar(a, b):
    '''Funcion que devuelve la multiplicacion de dos numeros'''
    return a*b

def dividir(a, b):
    '''Funcion que devuelve la division de dos numeros'''
    return a/b

def main():
    while True:
        os.system("cls")

        print("CALCULADORA")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicacion")
        print("4. Division")
        print("5. Salir")

        op = input("Elige una opcion")

        if op == "5":
            print("Adios!!")
            break

        if op in ["1","2","3","4"]:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
            
            print("\n----------------Resultados----------------")
            
            if op == "1":
                print(f"La suma es: {sumar(num1, num2)}")
            elif op == "2":
                print(f"La resta es: {restar(num1, num2)}")
            elif op == "3":
                print(f"La multiplicación es: {multiplicar(num1, num2)}")
            elif op == "4":
                print(f"La división es: {dividir(num1, num2)}")

            os.system("pause")
            
        else:
            print("Opción no válida, intenta de nuevo.")
            os.system("pause")

if __name__ == "__main__":
    main()







    
