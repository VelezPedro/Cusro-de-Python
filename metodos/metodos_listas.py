lista = lista = ([1, 2, 3, 4, 5])

cadena = "hola" 
#len devuelve la longitud de la lista
resultado = len(lista)

#append agrega un elemento al final de la lista
lista.append(6)  # Agrega el número 6 al final de la lista

print(lista)
print("Longitud de la lista:", len(lista))

#insert agrega un elemento a la lista en un idice especifico
lista.insert(2,"Agregado")  # Agrega el elemento "Agregado" en el índice 2 de la lista
print("Lista después de extend:", lista)

#extend agrega varios elementos al final de la lista
lista.extend([7, 8, 9])  # Agrega los números 7, 8 y 9 al final de la lista

#pop elimina un elemento de la lista en un índice especifico y lo devuelve
elemento_eliminado = lista.pop(3)  # Elimina el elemento en el índice 3 de la lista y lo devuelve
print("Elemento eliminado:", elemento_eliminado)
#-1 para eliminar el último elemento de la lista
lista.pop(-1)  # Elimina el último elemento de la lista
print("Lista después de pop:", lista)

#remove elimina un elemento específico de la lista
lista.remove("Agregado")  # Elimina el primer elemento con valor 2 de la lista
print("Lista después de remove:", lista)

#elimina todos los elementos de la lista
#lista.clear()  # Elimina todos los elementos de la lista
#print("Lista después de clear:", lista)

#sort ordena los elementos de la lista en orden ascendente , siempre que sean del mismo tipo
lista.sort()  # Ordena la lista en orden ascendente
#sort + reverse ordena los elementos de la lista en orden descendente
lista.sort(reverse=True)  # Ordena la lista en orden descendente

#reverse invierte el orden de los elementos de la lista
lista.reverse()  # Invierte el orden de los elementos de la lista
    
#index devuelve el índice del primer elemento que coincide con el valor especificado
indice = lista.index(6)  # Devuelve el índice del primer elemento con valor  
print("Índice del elemento 6:", indice)  

#set es una colección desordenada de elementos únicos
conjunto = set(lista)  # Convierte la lista en un conjunto para eliminar duplicados
