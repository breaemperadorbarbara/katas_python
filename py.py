from functools import reduce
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