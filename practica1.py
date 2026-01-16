'''
operacion de multiplicacion de a x b utlizando sumas
    a=3
    b=4
    salida: 3+3+3+3=12
'''

a = 3
b = 4

suma = 0
text = ""
cont = 0  

while cont < b:  
    suma += a  
    text += str(a) 
    
    if cont < b - 1: 
        text += "+" 
    cont += 1 

print("Resultado:" + text + "=" + str(suma))
