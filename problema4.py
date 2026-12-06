# Problema 4: Popularidad y actualidad de peliculas

peliculas = [
    ["Avatar", 2009, 8, "Ciencia ficcion"],
    ["Intensamente 2", 2024, 9, "Animacion"],
    ["Joker", 2019, 8, "Drama"],
    ["Super Mario Bros", 2023, 8, "Animacion"],
    ["Titanic", 1997, 9, "Romance"],
    ["Dune 2", 2024, 9, "Ciencia ficcion"],
    ["Sonic 3", 2024, 7, "Aventura"]
]

calificacion_minima = 8
anio_limite = 2020

def contar_peliculas(matriz):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion_minima and pelicula[1] >= anio_limite:
            contador += 1

    return contador

total = contar_peliculas(peliculas)

print("TOTAL DE PELICULAS QUE CUMPLEN LOS CRITERIOS:", total)
