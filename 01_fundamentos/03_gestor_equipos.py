'''
Fase 1

Requisitos del programa:

1. Crea una lista llamada equipo.
2. Introduce tres diccionarios, cada uno representando un Pokémon.
3. Cada diccionario debe contener nombre, tipo, nivel y PS.
4. Recorre la lista utilizando un bucle for.
5. Muestra los datos de cada Pokémon de forma ordenada.
6. Calcula y muestra el número de integrantes y el nivel medio.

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


Fase 2

Objetivo: transformar el código anterior en un programa organizado mediante funciones.

Mantén tus tres Pokémon iniciales y añade estas funcionalidades:
1. Crear una función mostrar_pokemon(pokemon) que muestre la ficha de un Pokémon.
2. Crear una función mostrar_equipo(equipo) que recorra la lista y utilice la función anterior.
3. Crear una función calcular_nivel_medio(equipo) que devuelva la media de niveles.
4. Crear una función buscar_pokemon(equipo, nombre) que busque un Pokémon por su nombre.
5. Crear una función registrar_pokemon(equipo, nombre, tipo, nivel, ps) que añada un Pokémon nuevo a la lista.
6. Impedir que se registren niveles inferiores a 1 o superiores a 100.
7. Impedir que se registren PS iguales o inferiores a 0.
8. Impedir que el equipo supere los seis integrantes.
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


#1. Crear una función mostrar_pokemon(pokemon) que muestre la ficha de un Pokémon.
def mostrar_pokemon(pokemon):
    print("=" * 45)
    print(f"Nombre: {pokemon['nombre']}")
    print(f"Tipo: {pokemon['tipo']}")
    print(f"Nivel: {pokemon['nivel']}")
    print(f"PS: {pokemon['ps']}")
    print("=" * 45)

#2. Crear una función mostrar_equipo(equipo) que recorra la lista y utilice la función anterior.
def mostrar_equipo(equipo):
      for pokemon in equipo: 
        mostrar_pokemon(pokemon)

#3. Crear una función calcular_nivel_medio(equipo) que devuelva la media de niveles.
def calcular_nivel_medio(equipo):
    nivel_medio = sum(pokemon["nivel"] for pokemon in equipo) / len(equipo)
    return nivel_medio

#4. Crear una función buscar_pokemon(equipo, nombre) que busque un Pokémon por su nombre.
def buscar_pokemon(equipo, nombre):
    for pokemon in equipo:
        if pokemon["nombre"].lower() == nombre.lower():
            return pokemon
    return None

#5. Crear una función registrar_pokemon(equipo, nombre, tipo, nivel, ps) que añada un Pokémon nuevo a la lista.
#6. Impedir que se registren niveles inferiores a 1 o superiores a 100.
#7. Impedir que se registren PS iguales o inferiores a 0.
#8. Impedir que el equipo supere los seis integrantes.
def registrar_pokemon(equipo, nombre, tipo, nivel, ps):
    if len(equipo) >= 6:
        print("No se puede registrar más Pokémon. El equipo ya tiene 6 integrantes.")
        return
    
    if nivel < 1 or nivel > 100:
        print("El nivel debe de estar entre 1 y 100.")
        return
    
    if ps <= 0:
        print("Los PS deben de ser mayores a 0.")
        return
    
    equipo.append({
            "nombre": nombre,
            "tipo": tipo,
            "nivel": nivel,
            "ps": ps
        })
        