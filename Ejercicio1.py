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

lista_numeros = []
for indice in range(1, 11):
    lista_numeros.append(random.randint(1, 10))

for numero in lista_numeros:
    print(numero, " ", numero ** 2, " ", numero ** 3)
    