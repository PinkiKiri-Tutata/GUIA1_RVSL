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

lista = []
numero = int(input("Introduce un número en la lista: "))
while numero >= 0:
    lista.append(numero)
    numero = int(input("Introduce un número en la lista: "))

for numero in lista:
    print(numero, " ", end="")