# LUIS EDUARDO CARELA 12-0869
# Disculpe que se los puse todos en el mismo archivo, profe. Ahí les puse los títulos de cada ejercicio.


#-------------------------------------------------------------------------------------------

# Ejercicio 1
# Leer un número entero y determinar si es negativo

numero = int(input("\nIngresa un número entero: "))

if numero < 0:
    print(f"{numero} es negativo.")
else:
    print(f"{numero} no es negativo.")

#---------------------------------------------------------------------------------------

# Ejercicio 2
# Leer un número entero y determinar cuántos dígitos tiene

numero_usuario = int(input("\nIngresa un número entero: "))

cantidad_digitos = len(str(abs(numero_usuario)))
print(f"El número {numero_usuario} tiene {cantidad_digitos} dígitos.")

#----------------------------------------------------------------------------------------------

# Ejercicio 3
# Leer un número entero y determinar si es primo

numero_primo = int(input("\nIngresa un número entero: "))

if numero_primo <= 1:
    print(f"{numero_primo} no es primo.")
else:
    es_primo = True
    for divisor in range(2, int(numero_primo ** 0.5) + 1):
        if numero_primo % divisor == 0:
            es_primo = False
            break

    if es_primo:
        print(f"{numero_primo} es primo.")
    else:
        print(f"{numero_primo} no es primo.")

#-------------------------------------------------------------------------------------------------

# Ejercicio 4
# Leer 4 enteros, almacenarlos en una lista y determinar en qué posición está el mayor

numeros_lista = []

print("\nIngresa 4 números enteros")
for indice in range(4):
    numero_ingresado = int(input(f"Ingrese el número {indice + 1}: "))
    numeros_lista.append(numero_ingresado)

mayor_numero = max(numeros_lista)
posicion_mayor = numeros_lista.index(mayor_numero)

print("Lista completa:", numeros_lista)
print(f"El mayor número es {mayor_numero} y está en la posición {posicion_mayor}.")

#-----------------------------------------------------------------------------------------------------------

# Ejercicio 5
# Eliminar duplicados de un listado

print("\nEliminar duplicados de la lista")
numeros_originales = [1, 1, 2, 3, 3, 2, 5, 6, 2, 7, 8, 4, 3, 1]

print("Lista original:", numeros_originales)

numeros_sin_duplicados = list(set(numeros_originales))
print("Lista sin duplicados:", numeros_sin_duplicados)
