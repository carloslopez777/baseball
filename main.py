from entidades.perro import Perro
from exceptions.perro_error import PerroError
from exceptions.edad_perro_error import EdadPerroError
from colorama import Fore, init
from txtanim import typewriter

init()
try:
    
    print("Ingresa el nombre del perro: ")
    nombre = input()

    print("Ingresa el color del perro: ")
    color = input()

    print("¿Cómo hace este perro?")
    onomatopeya = input()
    
    print("Ingresa la edad del perro: ")
    edad = int(input())

    perro = Perro(nombre, color, onomatopeya, edad)

    saludo = perro.saludar()
    #print(Fore.RED + saludo)
    typewriter("Esto es propósito para que escriba mucho texto. " + saludo, speed= 0.05)
    
except ValueError:
    print("El valor es inválido")
except PerroError as ex:
    print(ex.mensaje)
except EdadPerroError as ex:
    print(ex.mensaje)