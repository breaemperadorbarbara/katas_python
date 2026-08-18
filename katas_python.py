#---------------------------------------------------------------------------------------------------------------------------------------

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

#---------------------------------------------------------------------------------------------------------------------------------------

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

#---------------------------------------------------------------------------------------------------------------------------------------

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

#---------------------------------------------------------------------------------------------------------------------------------------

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

#---------------------------------------------------------------------------------------------------------------------------------------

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

#---------------------------------------------------------------------------------------------------------------------------------------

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

#---------------------------------------------------------------------------------------------------------------------------------------

# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()

def tupla_string(tupla):
    return str(tupla) # convierte cada tupla a string
    
        
lista_de_tuplas = [(1, "manzana"), (2, "pera"), (3, "plátano")]
lista_nueva = list(map(tupla_string,lista_de_tuplas)) # con la funcion map recorro toda la lista para aplicar la función
print(lista_nueva)

#---------------------------------------------------------------------------------------------------------------------------------------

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

#---------------------------------------------------------------------------------------------------------------------------------------

# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"].Usa la función filter()

def filtro_mascotas(lista):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    resultado = list(filter(lambda mascota: mascota not in prohibidas, lista))
    # función lambda para filtrar las mascotas prohibidas
    return resultado

#ejemplo de uso
mis_mascotas = ["Perro", "Mapache", "Gato", "Tigre", "Hámster"]
print(filtro_mascotas(mis_mascotas))

#---------------------------------------------------------------------------------------------------------------------------------------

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


#---------------------------------------------------------------------------------------------------------------------------------------

# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.

#creamos las excepciones personalizadas para menor de cero y mayor de 120
class MenorCero(Exception):
    pass
class MayorCientoVeinte(Exception):
    pass
def edad(num):
    #con la estructura try-except comprobamos si el valor introducido es correcto y entra dentro del rango, si es así imprimimos mensaje de edad, sino imprimimos el mensaje de error correspondiente
    try:
        edad_num = int(num)
        if edad_num < 0:
            raise MenorCero("No puedes ser menor de 0")
        elif edad_num > 120: 
            raise MayorCientoVeinte("No puedes ser mayor de 120")
        print(f"Tu edad es {edad_num}")

    except ValueError:
        print("Error: Por favor, ingrese valores numéricos válidos.")
    except MenorCero as e:
        print(e)
    except MayorCientoVeinte as e:
        print(e)

#ejemplo de uso
mi_edad = input("Ingrese su edad: ")
edad(mi_edad)

#---------------------------------------------------------------------------------------------------------------------------------------

#12. Genera una función que al recibir una frase devuelva una lista con la longitud de cada palabra. Usa la función map()

def longitud_palabras(frase):
    """calcula la longitud de cada palabra de una frase

    Args:
        frase (string): frase de la que queremos calcular la longitud de cada palabra

    Returns:
        lista: lista con la longitud de cada palabra
    """
    #separamos la frase en palabras usando split()
    palabras = frase.split()
    #usamos map() para aplicar la función len() a cada palabra y convertimos el resultado a lista
    longitudes = list(map(len, palabras))
    return longitudes

mi_frase = "Lo esencial es invisible a los ojos"
print(longitud_palabras(mi_frase))

#---------------------------------------------------------------------------------------------------------------------------------------

# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas .Usa la función map()

def may_min(cadena):
    letras_unicas = set(cadena) # con set eliminamos los caracteres duplicados

    resultado = list(map(lambda letra: (letra.lower(), letra.upper()), letras_unicas))
    #utilizamod una funcion lambda para crear la lista de tuplas
    return resultado

palabra = "onomatopeya"
print(may_min(palabra))

#---------------------------------------------------------------------------------------------------------------------------------------

# 14. Crea una función que retorne las palabras de una lista de palabras que comience con una letra en especifico. Usa la función filter()

def filtro_letra(letra, lista):
    resultado = list(filter(lambda palabra: palabra[0] == letra, lista))
    #busco el indice[0] de cada palabra para compararlo con la letra especifica 
    return resultado

#ejemplo de uso
mis_palabras = ["manzana", "pera", "melón", "uva"]
print(filtro_letra("m", mis_palabras))

#---------------------------------------------------------------------------------------------------------------------------------------

# 15.Crea una función lambda que sume 3 a cada número de una lista dada.

def suma_tres(lista):
    resultado = list(map(lambda numero: numero + 3, lista))
    return resultado

lista_num =[1,2,3,4,5]
print(suma_tres(lista_num))

#---------------------------------------------------------------------------------------------------------------------------------------

#16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter()

def filtro_string(cadena, num):
    palabras = cadena.split()
    resultado = list(filter(lambda palabra: len(palabra) > num, palabras))
    return resultado

cadena1 = "lo esencial es invisible a los ojos"
num1 = 3
print(filtro_string(cadena1,num1))

#---------------------------------------------------------------------------------------------------------------------------------------

# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos setenta y dos (572). Usa la función reduce()
from functools import reduce

def numero_list(lista):

    resultado = reduce(lambda acumulado, digito : acumulado * 10 + digito, lista)
    return resultado

lista_num = [5,7,2]
print(numero_list(lista_num))

#---------------------------------------------------------------------------------------------------------------------------------------

# 18. Escribe un programa en Python que cree una lista de diccionarios que contenga información de estudiantes (nombre, edad, calificación) y use la función filter para extraer a los estudiantes con una calificación mayor o igual a 90. Usa la función filter()
def filtro_calif(estudiantes):
 
    aprobado_alto = list(filter(lambda estudiante: estudiante["calificacion"] >= 90, estudiantes ))
    return aprobado_alto

estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 95},
        {"nombre": "Luis", "edad": 22, "calificacion": 85},
        {"nombre": "Marta", "edad": 19, "calificacion": 92},
        {"nombre": "Pedro", "edad": 21, "calificacion": 78}
]
print(filtro_calif(estudiantes))

#---------------------------------------------------------------------------------------------------------------------------------------

# 19. Crea una función lambda que filtre los números impares de una lista dada.

def impares(lista):

    resultado = list(filter(lambda numero: numero % 2 == 1, lista))
    return resultado

lista_num2 = [1,2,3,4,5,6,7,8,9,0]
print(impares(lista_num2))

#---------------------------------------------------------------------------------------------------------------------------------------

# 20. Para una lista con elementos tipo integer y string obtén una nueva lista sólo con los valores int. Usa la función filter()

def separar_elementos (lista):
    resultado = list(filter(lambda elemento: type(elemento) == int, lista))
    return resultado

#ejemplo de uso
lista_mixta = ["manzana", 5, "pera", 12, "uva", 3, "kiwi", 8]
print(separar_elementos(lista_mixta))

#---------------------------------------------------------------------------------------------------------------------------------------

# 21. Crea una función que calcule el cubo de un número dado mediante una función lambda

def cubo(num):
    resul = (lambda num: num **3) (num)
    return resul

num = 7
print(cubo(num))

#---------------------------------------------------------------------------------------------------------------------------------------

# 22. Dada una lista numérica, obtén el producto total de los valores de dicha lista.Usa la función reduce() .

def producto_lista(lista):
    total = reduce(lambda acumulado, digito: acumulado * digito, lista)
    return total

lista = [1,2,3,4,5]
print(producto_lista(lista))

#---------------------------------------------------------------------------------------------------------------------------------------

# 23. Concatena una lista de palabras.Usa la función reduce() .

def concatenar(lista):
    frase = reduce(lambda acumulado, palabra: acumulado + " " + palabra, lista)
    return frase

palabras = ["El", "conocimiento", "es", "poder"]
print(concatenar(palabras))

#---------------------------------------------------------------------------------------------------------------------------------------

# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce() .

def diferencia(lista):
    resul = reduce(lambda acumulado, digito: acumulado - digito, lista)
    return resul

numeros = [45, 120, 78, 200, 33, 150, 99]
print(diferencia(numeros))

numeros_altos = [1500, 2800, 4200, 9999, 15000, 87340, 120000]
print(diferencia(numeros_altos))

#---------------------------------------------------------------------------------------------------------------------------------------

#25. Crea una función que cuente el número de caracteres en una cadena de texto dada.

def contar_caracteres(string):
    resultado = len(string)
    return resultado

cadena = "lo esencial es invisible a los ojos"
print(contar_caracteres(cadena))

#---------------------------------------------------------------------------------------------------------------------------------------

#26. Crea una función lambda que calcule el resto de la división entre dos números dados.

def resto (num__1, num__2):
    resto = (lambda num1, num2: num1 % num2) (num__1, num__2)
    return resto

num_1 = 19
num_2 = 9
print(resto(num_1,num_2))

#---------------------------------------------------------------------------------------------------------------------------------------

# 27. Crea una función que calcule el promedio de una lista de números.

def promedio(lista):
    total_promedio = sum(lista)/len(lista)
    return total_promedio

lista_num = [1,2,3,4,5,6,7,8,9]
print(promedio(lista_num))

#---------------------------------------------------------------------------------------------------------------------------------------

#28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.

def buscar_duplicado(lista):
    nueva_lista = []
    for elemento in lista:
        if elemento not in nueva_lista:
            nueva_lista.append(elemento)
        else:
            return elemento
        
palabras = ["gato", "perro", "gato", "pájaro", "perro", "pez", "gato"]
print(buscar_duplicado(palabras))

#---------------------------------------------------------------------------------------------------------------------------------------

# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#', excepto los últimos cuatro.

def enmascarar(elemento):
    cadena = str(elemento)
    texto = ((len(cadena) - 4) * "#") + cadena[-4:]
    return texto

#ejemplo de uso
print(enmascarar("1234567890"))

#---------------------------------------------------------------------------------------------------------------------------------------

# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras  pero en diferente orden.

def anagramas(palabra1, palabra2):
    if sorted(palabra1) == sorted(palabra2):            
        return ("Las palabras son anagramas")
    else:
        return ("Las palabras no son anagramas")

print(anagramas("amor","roma"))

#---------------------------------------------------------------------------------------------------------------------------------------

# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un nombre para buscar en esa lista. Si el nombre está en la lista, se imprime un mensaje indicando que fue encontrado, de lo contrario, se lanza una excepción.
class NombreNoExiste(Exception):
    pass
def buscar_nombre():
    entrada = input("Introduce una lista de nombres separados por comas: ")
    lista = list(map(lambda nombre: nombre.strip(), entrada.split(",")))

    nombre = input("Introduce el nombre que desea buscar: ")

    try:
        mensaje = None
        if nombre not in lista:
            raise NombreNoExiste("El nombre no está en la lista")
        mensaje = ("El nombre está en la lista")
    except NombreNoExiste as e:
         mensaje = str(e)
    return mensaje

resultado = buscar_nombre()
print(resultado)

#---------------------------------------------------------------------------------------------------------------------------------------

# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y devuelve el puesto del empleado si está en la lista, de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.

def buscar_puesto(nombre_completo, empleados):
    resultado = list(filter(lambda empleado: empleado["nombre"] == nombre_completo, empleados))
    if not resultado:
        mensaje = "El empleado no trabaja aquí"
    else:
        mensaje = "El puesto del empleado es " + resultado[0]["puesto"]
    return mensaje

nombre1 = "Laura Gómez"
empleados = [
    {"nombre": "Carlos Ruiz", "puesto": "Desarrollador"},
    {"nombre": "Laura Gómez", "puesto": "Diseñadora"},
    {"nombre": "Marta López", "puesto": "Analista de datos"}
]

print(buscar_puesto(nombre1,empleados))

#---------------------------------------------------------------------------------------------------------------------------------------

#33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.

def suma(lista1, lista2):
    resultado = list(map(lambda a, b: a + b, lista1,lista2))
    return resultado

lista_1 = [1,2,3,4,5]
lista_2 = [6,7,8,9,0]

print(suma(lista_1,lista_2))

#---------------------------------------------------------------------------------------------------------------------------------------

# 34. Crea la clase Arbol , define un árbol genérico con un tronco y ramas como atributos. Los métodos disponibles son: crecer_tronco , nueva_rama , crecer_ramas , quitar_rama e info_arbol . El objetivo es implementar estos métodos para manipular la estructura del árbol.
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
# 6. Implementar el método
# info_arbol para devolver información sobre la longitud del tronco, el número de ramas y las longitudes de las mismas.
# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6. Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.


class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        for i in range(len(self.ramas)):
            self.ramas[i] = self.ramas[i] + 1

    def quitar_rama(self, posicion):
        del self.ramas[posicion]

    def info_arbol(self):
        longitud_t = self.tronco
        n_ramas = len(self.ramas)
        longitud_r = self.ramas
        return  (f"La longitud del tronco es {longitud_t}\n el número de ramas es {n_ramas} \n y la longitud de las ramas es {longitud_r}")

# Caso de uso
mi_arbol = Arbol()             # 1. Crear un árbol
mi_arbol.crecer_tronco()       # 2. Hacer crecer el tronco una unidad
mi_arbol.nueva_rama()          # 3. Añadir una nueva rama
mi_arbol.crecer_ramas()        # 4. Hacer crecer todas las ramas una unidad
mi_arbol.nueva_rama()          # 5. Añadir dos nuevas ramas
mi_arbol.nueva_rama()
mi_arbol.quitar_rama(2)        # 6. Retirar la rama en la posición 2
print(mi_arbol.info_arbol())   # 7. Obtener información del árbol

#---------------------------------------------------------------------------------------------------------------------------------------

# 36. Crea la clase UsuarioBanco ,representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para realizar operaciones como retirar dinero, transferir dinero desde otro usuario y agregar dinero al saldo.
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False .
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del usuario. Lanzará un error en caso de no
# poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia desde otro usuario al usuario actual.
# Lanzará un error en caso de no poder hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
# PROYECTO LÓGICA: Katas de Python 3
# 2. Agregar 20 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".
class SaldoInsuficienteError(Exception):
    pass
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if cantidad > self.saldo:
            raise SaldoInsuficienteError("No tienes saldo suficiente")
        else:
            self.saldo = self.saldo - cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        
        otro_usuario.retirar_dinero(cantidad)   # el otro usuario retira la cantidad de su saldo
        self.saldo = self.saldo + cantidad              # el usuario actual suma esa cantidad

    def agregar_dinero(self, cantidad):
        self.saldo = self.saldo + cantidad


    # Caso de uso
alicia = UsuarioBanco("Alicia", 100, True)   # 1. Crear a Alicia
bob = UsuarioBanco("Bob", 50, True)          # 1. Crear a Bob

bob.agregar_dinero(20)                        # 2. Agregar 20 al saldo de Bob -> 70
try:
    alicia.transferir_dinero(bob, 80)
except SaldoInsuficienteError as e:
    print(e)             # 3. Transferir 80 de Bob a Alicia


alicia.retirar_dinero(50)                     # 4. Retirar 50 del saldo de Alicia

print(alicia.saldo)
print(bob.saldo)

#---------------------------------------------------------------------------------------------------------------------------------------

#37. Crea una función llamada procesar_texto que procesa un texto según la opción especificada: contar_palabras ,reemplazar_palabras , eliminar_palabra . Estas opciones son otras funciones que tenemos que definir primero y llamar dentro de la función procesar_texto .
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que aparece cada palabra en el texto. Tiene
# que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una palabra_original del texto por una palabra_nueva . Tiene
# que devolver el texto con el remplazo de palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver el texto con la palabra
# eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción(entre "contar", "reemplazar", "eliminar") y un
# número de argumentos variable según la opción indicada.
# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto

def contar_palabras(texto):
    palabras = texto.split()
    conteo = {}
    for palabra in palabras:
        if palabra in conteo:
            conteo[palabra] += 1
        else:
            conteo[palabra] = 1
    return conteo

def reemplazar_palabra(texto, palabra_original, palabra_nueva):
        return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    return reemplazar_palabra(texto, palabra, "")
        
def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabra(texto, args[0], args[1])
    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])


# Caso de uso
mi_texto = "el gato come pescado y el gato duerme"

print(procesar_texto(mi_texto, "contar"))
# {"el": 2, "gato": 2, "come": 1, "pescado": 1, "y": 1, "duerme": 1}

print(procesar_texto(mi_texto, "reemplazar", "gato", "perro"))
# "el perro come pescado y el perro duerme"

print(procesar_texto(mi_texto, "eliminar", "pescado"))
# "el gato come  y el gato duerme"

#---------------------------------------------------------------------------------------------------------------------------------------

# 38. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada por el usuario.

def hora_dia():
    hora_entrada = input("Introduzca la hora: (formato 24h)")
    hora = int(hora_entrada)
    if hora > 6 and hora < 13 :
        mensaje = "Es de día por la mañana"
    elif hora >= 13 and hora < 20:
        mensaje = "Es de día por la tarde"
    elif hora >= 20 and hora <= 24 or hora >= 0 and hora <= 6:
        mensaje = "Es de noche"
    else:
        mensaje = "La hora es erronea"
    return mensaje


#ejemplo de uso
print(hora_dia())

#---------------------------------------------------------------------------------------------------------------------------------------

# 39. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica.
# Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente

def calificaciones():
    nota_entrada = input("Introduce tu nota: ")
    nota_num = int(nota_entrada)
    if nota_num >= 0 and nota_num <= 69:
        calificacion = "insuficiente"
    elif nota_num >= 70 and nota_num <= 79:
        calificacion = "bien"
    elif nota_num >= 80 and nota_num <= 89:
        calificacion = "muy bien"
    elif nota_num >= 90 and nota_num <= 100:
        calificacion = "excelente"
    else:
        calificacion = "calificación erronea"
    return calificacion

print(calificaciones())

#---------------------------------------------------------------------------------------------------------------------------------------

#40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo" , "circulo" o "triangulo" ) y datos (una tupla con los datos necesarios para calcular el área de la figura).

import math

def calcular_area(figura, datos):
    if figura == "rectangulo":
        base = datos[0]
        altura = datos[1]
        area = base * altura
    elif figura == "circulo":
        radio = datos[0]
        area = math.pi * (radio**2) 
    elif figura == "triangulo":
        base = datos[0]
        altura = datos[1]
        area = (base * altura) /2
    else:
        area = "No se reconoce la figura"
    return area

#ejemplo de uso
print(calcular_area("rectangulo", (5, 3)))   # 5 * 3 = 15
print(calcular_area("circulo", (4,)))         # π * 4² ≈ 50.27
print(calcular_area("triangulo", (6, 2)))    # (6*2)/2 = 6.0
print(calcular_area("hexagono", (1, 2)))     # "No se reconoce la figura"

#---------------------------------------------------------------------------------------------------------------------------------------

# 41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe hacer lo siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor del cupón sea válido (es decir, mayor
# a cero). Por ejemplo, descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else para llevar a cabo estas acciones en tu programa de Python.
def descuentos():
    precio = float(input("Introduce el precio original: "))
    tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ")

    if tiene_cupon == "sí":
        valor_cupon = int(input("Introduzca el valor del cupón: "))
        if valor_cupon > 0:
            precio_final = precio - valor_cupon
        else:
            precio_final = precio
        
    else:
        precio_final = precio
    return precio_final

print(descuentos())

#---------------------------------------------------------------------------------------------------------------------------------------







