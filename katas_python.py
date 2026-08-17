# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias
# de cada letra en la cadena. Los espacios no deben ser considerados.

def contar_frecuencias(cadena):
    """función para contar la frecuencia de cada letra en una cadena de texto

    Args:
        cadena (string)

    Returns:
        diccionario con las frecuencias de cada letra
    """
    frecuencias = {} # Diccionario para almacenar las frecuencias de las letras
    for letra in cadena: # Iterar sobre cada letra en la cadena
        if letra != ' ': # Ignorar espacios
            if letra in frecuencias: # Si la letra ya está en el diccionario, incrementar su frecuencia
                frecuencias[letra] += 1
            else: # Si la letra no está en el diccionario, agregarla con frecuencia 1
                frecuencias[letra] = 1
    return frecuencias # Devolver el diccionario con las frecuencias de las letras

# Ejemplo de uso
cadena = "Hola mundo"
resultado = contar_frecuencias(cadena)
print(resultado)  # Salida: {'H': 1, 'o': 2, 'l': 1, 'a': 1, 'm': 1, 'u': 1, 'n': 1, 'd': 1}

# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map()

#creamos la función que calcula el doble de un número
def doble(num):
    """calcula el doble de un numero

    Args:
        num (int, floar): el número del que queremos calcular el doble
    """
    return num * 2

lista_num = [1,2,3,4]
print(f"la lista original antes de elevar cada elemento al cuadrado es: {lista_num}")

#creamos una nueva lista con el resultado de aplicar la función doble a cada numero con la función map
lista_resul = list(map(doble,lista_num))
print(f"El resultado de la función map después de convertilo a lista es: {lista_resul}")


# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

def encontrar_palabras(lista, palabra):
    """busca las palabras que coincidan con la palabra objetivo

    Args:
        lista (lista)
        palabra (string)

    Returns:
        lista: solo palabras coincidentes
    """
    nueva_lista = [] #lista vacía para guardas las palabras coincidentes

    for string in lista: #bucle para iterar sobre la lista
        if palabra in string: #comprobamos si la palabra objetivo coincide con la palabra de la lista   
            nueva_lista.append(string) #si coincide la añadimos a la nueva lista
    return nueva_lista

# ejemplo de uso

palabras = ["casa", "cascabel", "perro", "mascota"]
print(encontrar_palabras(palabras, "cas"))
# como resultado obtenemos ['casa', 'cascabel']

# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map()

def diferencia_listas(lista1, lista2):
    """calcula la diferencia entre dos valores de dos listas distintas

    Args:
        lista1 (lista): lista de numeros int
        lista2 (lista): lista de numeros int

    Returns:
        lista: lista de numeros int
    """
#creamos la función usando una función lambda, usando 2 parámetros, a y b, que salen de ambas listas
    resultado = list(map(lambda a, b: a - b, lista1, lista2))
    return resultado

#ejemplo de uso
listax = [10, 20, 30]
listay = [1, 5, 8]
resul_final = diferencia_listas(listax, listay)
print(f"El resultado es {resul_final}")


# 5. Ecribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado, que por defecto es 5. La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota aprobado. Si es así, el estado será "aprobado", de lo contrario, será "suspenso". La función debe devolver una tupla que contenga la media y el estado.


def notas (lista_notas, nota_aprobado):
    """función para calcular la media de notas y el estado de un alumno

    Args:
        lista_notas (lista): _lista de int_
        nota_aprobado (_int_): _int_

    Returns:
        _tupla_
    """
    lista_print = [] #lista vacia para guardar la media y el estado
    media = sum(lista_notas)/ len(lista_notas) #calculamos la media con las funciones sum() y len()
    lista_print.append(media)
    if media >= nota_aprobado:
        lista_print.append("aprobado")
    else: 
        lista_print.append("suspenso")
    tupla_notas = tuple(lista_print) #convertimos la lista a tupla
    return tupla_notas

#ejemplo de uso
notas_alumna = [7,6,9,5]
nota_ap_alumna = 5
estado_alumna = notas(notas_alumna, nota_ap_alumna)

print (f"La media y el estado de las notas de la alumna son {estado_alumna}")

# 6. Escribe una función que calcule el factorial de un número de manera recursiva.

def factorial(n):
    """_calcular el factorial de un número_

    Args:
        n (_int_)
    """
    if n == 1:
        return n
    else:
        return n * factorial(n-1)
#ejemplo de uso
print(factorial(6))

# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()

def tupla_string(tupla):
    return str(tupla) # convierte cada tupla a string
    
        
lista_de_tuplas = [(1, "manzana"), (2, "pera"), (3, "plátano")]
lista_nueva = list(map(tupla_string,lista_de_tuplas)) # con la funcion map recorro toda la lista para aplicar la función
print(lista_nueva)


#8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje indicando si la división fue exitosa o no.

def div_num(num1, num2):
    """función para dividir dos números

    Args:
        num1 (_float_)
        num2 (_float_)
    """
    try:
        #bloque de código que puede generar una excepción
        resultado = float(num1) / float(num2)
        print(f"La división fue exitosa. El resultado es: {resultado}")
    except ZeroDivisionError:
        #bloque de código que se ejecuta si ocurre una excepción de división por cero
        print("Error: No se puede dividir por cero.")
    except ValueError:
        #bloque de código que se ejecuta si ocurre una excepción de valor no numérico
        print("Error: Por favor, ingrese valores numéricos válidos.")
    

    #ejemplo de uso
num1 = input("Ingrese el primer número: ")  
num2 = input("Ingrese el segundo número: ")
div_num(num1, num2)       


# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"].Usa la función filter()

def filtro_mascotas(lista):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    resultado = list(filter(lambda mascota: mascota not in prohibidas, lista))
    # función lambda para filtrar las mascotas prohibidas
    return resultado

#ejemplo de uso
mis_mascotas = ["Perro", "Mapache", "Gato", "Tigre", "Hámster"]
print(filtro_mascotas(mis_mascotas))


# 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

#creamos una excepción personalizada
class ListaVaciaError(Exception):
    pass
def calc_promedio(lista):
    """recibe una lista de números y calcula el promedio

    Args:
        lista 
    """
    
    try:
        promedio = None
        #comprobamos la excepción y calculamos el promedio
        if not lista:
            raise ListaVaciaError("La lista está vacía")
        promedio = sum(lista) / len(lista)
    except ListaVaciaError as e:
         print(e)
    return promedio

#ejemplo de uso
print(calc_promedio([2, 4, 6]))



# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.



































































