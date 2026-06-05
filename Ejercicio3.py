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

notas = []
for indice in range(1, 6):
    while True:
        nota = int(input("Introduce la nota %d: " % indice))
        if nota >= 0 and nota <= 100: 
            break
    notas.append(nota)

print("Notas: ", end="")
for nota in notas:
    print(nota, " ", end="")
print()
print("Nota media: ", sum(notas) / len(notas))
print("Nota max: ", max(notas))
print("Nota min: ", min(notas))