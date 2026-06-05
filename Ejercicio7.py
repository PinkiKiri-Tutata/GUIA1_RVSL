# Raymundo Valentino Solorzano larios
# Ejercicio de listas

import random
import pyfiglet
from colorama import init, Fore, Style
from rich.console import Console

init()
colores = [Fore.CYAN, Fore.GREEN, Fore.YELLOW, Fore.MAGENTA, Fore.BLUE, Fore.RED]
color_aleatorio = random.choice(colores)

titulo = pyfiglet.figlet_format("Raymundo")
print(color_aleatorio + titulo + Style.RESET_ALL)
console = Console()

lista1 = []
lista2 = []
lista3 = []

for indice in range(1, 6):
    lista1.append(int(input("Introduce el elemento %d del vector1: " % indice)))
for indice in range(1, 6):
    lista2.append(int(input("Introduce el elemento %d del vector2: " % indice)))

for indice in range(0, 5):
    lista3.append(lista1[indice] + lista2[indice])

print("La suma de los vectores es:")
for numero in lista3:
    print(numero, " ", end="")