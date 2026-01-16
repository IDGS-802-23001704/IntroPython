import os

def main():
    os.system("cls")
    x = int(input("Ingresa el numero "))
    print(f"Tabla del {x}")
    
    for i in range(1, 11):
        resultado = x * i
        print(f"{x} * {i} = {resultado}")

if __name__ == "__main__":
    main()