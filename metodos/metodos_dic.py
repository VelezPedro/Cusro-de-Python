diccionario = {
    "nombre": "Pedro",
    "apellido": "Velez",
    "edad": 30
}

claves = diccionario.keys()  # Obtiene las claves del diccionario
print("Claves del diccionario:", claves)

valor_de_nombre = diccionario.get("nombre")  # Obtiene el valor asociado a la clave "nombre" /si no encuentra , devuelve none, no lanza excepción
print("Valor de la clave 'nombre':", claves)

#valor_de_apellido = diccionario["apellido"]  # Obtiene el valor asociado a la clave "apellido" /si no encuentra , lanza una excepción

#clear elimina todos los elementos del diccionario
#diccionario.clear()  # Elimina todos los elementos del diccionario
#print("Diccionario después de clear:", diccionario)

#eliminamos un elemento del diccionario
print(diccionario)
#diccionario.pop("apellido")  # Elimina el elemento con la clave "apellido"
#diccionario.pop("nombre","edad")  # Elimina el elemento con la clave "apellido", si no existe devuelve "edad" en vez de lanzar una excepción
#print("Diccionario después de eliminar 'apellido':", diccionario)

#obtenemos un elemento del diccionario iterable, para poder accerder a sus elementos.
diccionario_iterable = diccionario.items()  # Obtiene un iterable de tuplas (clave, valor)
print("Elementos del diccionario como iterable:", diccionario_iterable)