'''
Requisitos del programa:

1. Crea una lista llamada equipo.
2. Introduce tres diccionarios, cada uno representando un Pokémon.
3. Cada diccionario debe contener nombre, tipo, nivel y PS.
4. Recorre la lista utilizando un bucle for.
5. Muestra los datos de cada Pokémon de forma ordenada.
6. Calcula y muestra el número de integrantes y el nivel medio.

'''


equipo = [
    {
        "nombre": "Zoroark",
        "tipo": "Siniestro",
        "nivel": 45,
        "ps": 85
    },
    {
        "nombre": "Pikachu",
        "tipo": "Eléctrico",
        "nivel": 30,
        "ps": 60
    },
    {
        "nombre": "Bulbasaur",
        "tipo": "Planta/Veneno",
        "nivel": 25,
        "ps": 50
    }
]

for pokemon in equipo:
    print("=" * 45)
    print(f"Nombre: {pokemon['nombre']}")
    print(f"Tipo: {pokemon['tipo']}")
    print(f"Nivel: {pokemon['nivel']}")
    print(f"PS: {pokemon['ps']}")
    print("=" * 45)

nivel_medio = sum(pokemon ["nivel"] for pokemon in equipo) / len(equipo)
print(f"Nivel medio del equipo: {nivel_medio:.2f}")
print("=" * 45)
