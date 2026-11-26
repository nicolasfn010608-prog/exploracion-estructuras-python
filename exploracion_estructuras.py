peliculas = ["El Ascenso de las Tortugas Ninja", "The Boys", "Hazbin Hotel"]

coordenadas = (10.5, -74.2)

lenguajes = {"Python", "C++", "Python", "HTML"}

libro = {
    "título": "Tear In Time",
    "autor": "Andrew Joustra",
    "año": "2026"
}

print("--- Tipos de datos ---")
print(type(peliculas))
print(type(coordenadas))
print(type(lenguajes))
print(type(libro))

print("\n--- Acceso en lista ---")
print("Primera pelicula:", peliculas[0])

coordenadas[0] = 10,5

print("\n--- Conjunto de lenguajes (sin duplicados) ---")
print(lenguajes)