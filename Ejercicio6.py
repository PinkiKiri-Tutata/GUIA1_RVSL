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

dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
nombre_mes = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
              "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

while True:
    mes = int(input("Introduce un mes (1-12): "))
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto.")
    if mes >= 1 and mes <= 12: 
        break

print("El mes de", nombre_mes[mes - 1], "tiene", dias[mes - 1], "días.")