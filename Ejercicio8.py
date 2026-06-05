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

nombres = []
edades = []
while True:
    nombre = input("Dime el nombre de un alumno: ")
    if nombre != "*":
        nombres.append(nombre)
        edades.append(int(input("Dime su edad: ")))
    if nombre == "*": 
        break

edad_max = max(edades)
print("Alumnos mayores de edad")
print("=======================")
for nombre, edad in zip(nombres, edades):
    if edad >= 18:
        print(nombre)

print("Alumnos mayores")
print("===============")
for nombre, edad in zip(nombres, edades):
    if edad == edad_max:
        print(nombre)