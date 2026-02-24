from src.data import movie_db
from src.config.constans import VIEW, NOT_VIEW

# Movies
# - Title: str
# - Year: int
# - director: str
# - synopsis: str
# - viewed: bool


def list_movie():
    if not __check_if_movies():
        return
    for index, movie in enumerate(movie_db, start=1):
        movie_status = VIEW if movie["viewed"] else NOT_VIEW
        print(f"{index} - {movie['title']} - {movie_status}")


def add_movie():
    title = input("Titulo: ")
    year = input("Año: ")
    director = input("Director: ")
    movie = {
        "title": title,
        "year": int(year) if year.isnumeric() else 0,
        "director": director,
        "synopsis": "",
        "viewed": False,
    }
    movie_db.append(movie)


def view_movie():
    if not __check_if_movies():
        return
    movie = __find_movie()
    if movie is None:
        return
    print(movie)


def update_movie():
    if not __check_if_movies():  # Llamamos a la funcion para chequear si hay peliculas
        return

    movie = __find_movie()  # Llamamos a la funcion que busca la pelicula que queremos

    if movie is None:  # Esta condicion controla que este la pelicula y que no sea None
        return

    new_title = str(input(f"Nuevo Titulo-[{movie['title']}]: "))
    new_year = str(input(f"Nuevo Año-[{movie['year']}]: "))
    new_director = str(input(f"Nuevo Director-[{movie['director']}]: "))
    new_viewed = str(input(f"Vista S/N-[{movie['viewed']}]: "))

    if new_title:
        movie["title"] = new_title
    if new_year:
        movie["year"] = int(new_year)
    if new_director:
        movie["director"] = new_director
    if new_viewed:
        movie["viewed"] = True if new_viewed.upper() == "S" else False

    print(f"Datos actualizados: {movie}")


def delete_movie():
    if not __check_if_movies():
        return
    list_movie()
    option = int(input(f'Ingrese la pelicula que desea eliminar [1-{len(movie_db)}]: '))
    movie_db.pop(option -1)


def __check_if_movies():
    if not movie_db:
        print("No hay peliculas cargadas")
        return False
    return True


def __find_movie() -> dict | None:
    list_movie()
    option = int(input(f"Elije una pelicula [1-{len(movie_db)}]: "))
    for index, movie in enumerate(movie_db, start=1):
        if index == option:
            return movie
        else:
            print("Pelicula no encontrada")
            return None
