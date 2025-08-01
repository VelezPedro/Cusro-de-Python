cadena1= "Hola Mundo"
cadena2= "Python es genial"

#dir muestra los métodos disponibles para un objeto
print("Métodos disponibles para cadena1:")
dir(cadena1)  # Muestra los métodos disponibles para cadena1
#print(dir(cadena1)) 

#convierte a mayúsculas
mayusculas = cadena1.upper()  # Convierte la cadena a mayúsculas
print("Resultado de cadena1.upper():", mayusculas)

#convierte a minúsculas
minusculas = cadena2.lower()  # Convierte la cadena a minúsculas    
print("Resultado de cadena2.lower():", minusculas)

#convierte la primera letra a mayúscula
capitalizada = cadena1.capitalize()  # Convierte la primera letra a mayúscula   
print("Resultado de cadena1.capitalize():", capitalizada)

#buscamos una subcadena y si no la encuentra devuelve -1
busqueda_find = cadena1.find("Mundo")  # Busca la subcadena "Mundo" en cadena1
print("Resultado de cadena1.find('Mundo'):", busqueda_find)

#index de una subcadena , busca el indice de la subcadena y si no la encuentra devuelve una excepción

   # busqueda_index = cadena1.index("1")  # Busca el índice de la subcadena "Mundo" en cadena1
    #print("Resultado de cadena1.index('Mundo'):", busqueda_index)
    
    
#si es numerico , devolvemos True o False
es_numerico = cadena1.isnumeric()  # Verifica si la cadena es numérica
print("Resultado de cadena1.isnumeric():", es_numerico)

#si es alfanumerico , devolvemos True o False. Los espacios no cuentan como caracteres alfanuméricos
es_alfanumerico = cadena2.isalnum()  # Verifica si la cadena es alfanumérica
print("Resultado de cadena2.isalnum():", es_alfanumerico)

#count devuelve el número de veces que aparece una subcadena en la cadena
contar_coicidencias = cadena1.count("o")  # Cuenta las ocurrencias de la letra "o" en cadena1/ so devuelve 0 signidifica que no hay coincidencias

#len devuelve la longitud de la cadena
longitud_cadena1 = len(cadena1)  # Longitud de cadena1

#startswith verifica si la cadena comienza con una subcadena específica
starts_with = cadena1.startswith("hola")  # Verifica si cadena1 comienza con "hola"

#endswith verifica si la cadena termina con una subcadena específica
ends_with = cadena1.endswith("genial")  # Verifica si cadena2 termina con "genial"

#remplace reemplaza una subcadena por otra en la cadena
remplazada = cadena1.replace("Mundo", "Python")  # Reemplaza "Mundo" por "Python" en cadena1

#slipt divide la cadena en una lista de subcadenas y devuelve en tipo lista
dividida = cadena1.split(" ")  # Divide cadena1 en una lista de subcadenas usando el espacio como separador