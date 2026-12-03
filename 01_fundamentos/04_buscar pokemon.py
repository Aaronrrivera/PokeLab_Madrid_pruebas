'''
Requisitos del ejercicio:
1. Crea una lista llamada equipo con tres diccionarios de Pokémon.
2. Define una función buscar_pokemon(equipo, nombre).
3. Busca un Pokémon que exista.
4. Busca otro que no exista.
5. Comprueba qué devuelve la función en ambos casos.
6. Muestra un mensaje diferente según se haya encontrado o no.

'''

#1. Crea una lista llamada equipo con tres diccionarios de Pokémon.
equipo = [
    {"nombre": "Zoroark",
     "tipo": "Siniestro",
     "nivel": 45,
     "ps": 85
     },
    {"nombre": "Pikachu",
     "tipo": "Eléctrico",
     "nivel": 30,
     "ps": 60
     },
    {"nombre": "Bulbasaur",
     "tipo": "Planta/Veneno",
     "nivel": 25,
     "ps": 50
     }
]

#2. Define una función buscar_pokemon(equipo, nombre).
def buscar_pokemon(equipo, nombre):
    for pokemon in equipo:
        if pokemon["nombre"].lower() == nombre.lower():
            return pokemon
    else:
        print(f"No se encontró el Pokémon {nombre}")
    return None