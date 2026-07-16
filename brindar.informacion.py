nombre = input("Ingrese el nombre del artista, película o serie: ").lower()
match nombre:
    case "shakira":
        info = "Cantante colombiana, conocida por éxitos como Hips Don't Lie"
    case "titanic":
        info = "Película de 1997 dirigida por James Cameron"
    case "breaking bad":
        info = "Serie de televisión sobre un profesor que se convierte en fabricante de drogas"
    case "coldplay":
        info = "Banda británica de rock alternativo formada en 1996"
    case "stranger things":
        info = "Serie de ciencia ficción y terror ambientada en los años 80"
    case _:
        info = "Información no disponible"
print(info)