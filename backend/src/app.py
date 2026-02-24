from termcolor import cprint

from src.helpers.console_helpers import clear_console, show_menu, sleep
from src.controllers.movies_controllers import (
    list_movie,
    add_movie,
    view_movie,
    update_movie,
    delete_movie,
)


def run():  # Funcion que inicia el programa
    while True:
        clear_console()
        show_menu()

        option = str(input("Ingrse una opcion del menu: "))
        match option:
            case "1":
                clear_console()
                list_movie()
                sleep()
            case "2":
                clear_console()
                add_movie()
                sleep()
            case "3":
                view_movie()
            case "4":
                update_movie()
            case "5":
                delete_movie()
            case "0":
                print("Programa Finalizado! 👋")
                break
            case _:
                cprint(
                    "La opcion ingresada es incorrecta", "red", attrs=["bold", "blink"]
                )
