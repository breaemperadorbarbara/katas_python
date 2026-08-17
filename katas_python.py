# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias
# de cada letra en la cadena. Los espacios no deben ser considerados.

def contar_frecuencias(cadena):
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
