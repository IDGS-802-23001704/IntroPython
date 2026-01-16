lista1=["Juan",33,"9.5","False","Lopez","1.72"]
print(lista1)
print(lista1[:])
print(lista1[2])
print(lista1[-1])
print(lista1[0:3])
print(lista1[3:])

lista1.append("Vargas")
print(lista1)

lista1.insert(2, "Nadia") #Inserta en la posicion indicada
print(lista1)

lista1.extend(["Uno",2.2, True]) #Agrega al final
print(lista1)

lista1.remove(33) 
print(lista1)
lista1.pop() #Lo añade al ultimo ugar de la lista
print(lista1)

lista2=["tres","cuatro"]
lista3=lista1+lista2
print(lista3)

print(lista2*4)
lista4=[2,1,5,4,3]
print(lista4)
print(lista4.sort())
print(lista4)


'''PEdir al usuario que imprima 20 numeros repetidos y sin repetir los almacene en una 
lista y luego muestre ordenada la lista ordenada de menor a mayor, 
tambien nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos entre pare e impares'''



