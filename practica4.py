'''Pedir al usuario que imprima 20 numeros repetidos y sin repetir los almacene en una 
lista y luego muestre ordenada la lista ordenada de menor a mayor, 
tambien nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos entre pare e impares'''

lista1=[4,3,1,5,2,7,5,9,6,3,2,4,8,5,4,7,8,1,2,4,7,9,6]
print(lista1)
print(lista1[:])


lista2=["tres","cuatro"]
lista3=lista1+lista2
print(lista3)

print("Lista ordenada: ")
lista1.sort()
print(lista1)

pares = []
impares = []

for num in lista1:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print("Pares:", pares)
print("Impares:", impares)

print("Conteo de repetidos:")

for num in set(lista1):
    cont = lista1.count(num)
    if cont > 1:
        print(f"El {num} se repite {cont} veces")













