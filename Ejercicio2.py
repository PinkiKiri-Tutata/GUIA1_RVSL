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
for indice in range(1, 6):
    lista1.append(input("Dame la cadena %d: " % indice))

lista2 = lista1[::-1]

for cadena in lista2:
    print(cadena)