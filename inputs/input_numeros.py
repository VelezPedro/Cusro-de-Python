#pedirle un numeor al usuario
numero = input("Introduce un número: ")
print("El número introducido es:", numero)  
print("Cuando queremos multiplicar un número por 2, debemos convertirlo a entero o float. si no nos pasa esto= " + numero * 2)  # Esto no funcionará como se espera, ya que 'numero' es un string
numero = int(numero)  # Convertimos el string a entero
print("El número multiplicado por 2 es:", numero * 2)  # Ahora funcionará correctamente

#convertimos el dato a float
numero_float = float(numero)  # Convertimos el entero a float
# Ahora podemos realizar operaciones con el número como un float
print("El número como float es:", numero_float)  # Mostramos el número como float
print("El número multiplicado por 2 como float es:", numero_float * 2)
print("Si el usuario introduce un número decimal, este se convierte a float, no a entero. Pero si introduce un número decimal en la variable int, esto lanzará una excepción.")
         