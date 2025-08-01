#datos compuestos que se pueden modificar
# Tipos de datos compuestos en Python
lista = [ "Python", "Java", True, "JavaScript" , 1.75 ]
print(lista)

# Acceso a elementos de la lista
print(lista[0])  # Primer elemento

# Tupla es inmutables y se define con paréntesis
tupla = ( "Python", "Java", True, "JavaScript" , 1.75 )
print(tupla) 

# Conjunto set se crea con llaves y no permite duplicados
# Los elementos no tienen un orden específico
# no me permite entrar por indice
conjunto = { "Python", "Java", True, "JavaScript" , 1.75 }
print(conjunto)


# Diccionario es una colección de pares clave-valor
# se define con llaves y permite acceder a los valores por clave
# Los valores pueden ser de cualquier tipo, incluyendo otros tipos compuestos   
# y no permite duplicados en las claves
# Acceso a un valor por su clave    
# Valores desordenados
# Los diccionarios son mutables, es decir, se pueden modificar después de su creación
diccionario = {
    "nombre": "pedro",
    "apellido": "velez",
    "booleano": True,
    "numero_decimal": 1.75 
}
print(diccionario["apellido"])  # Acceso por clave