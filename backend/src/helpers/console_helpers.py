import os
import time

from termcolor import cprint


def sleep():
    time.sleep(4)


def clear_console():
    if os.name == "nt":  # Si el sistema es Windows
        os.system("cls")
    else:
        os.system("clear")  # Si el sistema es Linux


def show_menu():
    cprint("--- Mis Peliculas ---", "red", attrs=["bold"])
    cprint("1. Ver lista de Peliculas", "blue")
    cprint("2. Agregar Pelicula", "blue")
    cprint("3. Ver Descripcion de la Peliucula", "blue")
    cprint("4. Editar Pelicula", "blue")
    cprint("5. Eliminar Pelicula", "blue")
    print()
    cprint("0. Salir", "yellow", attrs=["bold"])
    print()
