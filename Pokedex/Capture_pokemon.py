# Capture_pokemon.py

""" 
Autor: Guilherme
Data: 2026-12-19
Versão: 1.0
Python version: 3.14.7
Não necessário nenhuma instalação
Execute na pasta onde está o arquivo o seguinte comando: python3 Capture_pokemon.py ou python Capture_pokemon.py no Windows

"""


import asyncio
import random
import time
import os

#lista de pokemons por região
POKEMONS_KANTO = [
    "Pikachu", "Bulbasaur", "Charmander", "Squirtle", "Eevee",
    "Snorlax", "Mewtwo", "Gengar", "Dragonite", "Jigglypuff",
]

POKEMONS_JOHTO = [
    "Chikorita", "Cyndaquil", "Totodile", "Togepi", "Lugia",
    "Ho-Oh", "Umbreon", "Espeon", "Tyranitar", "Scizor",
]

POKEMONS_HOENN = [
    "Treecko", "Torchic", "Mudkip", "Gardevoir", "Rayquaza",
    "Kyogre", "Groudon", "Blaziken", "Salamence", "Absol",
]

#funcao para limpar a tela do terminal
def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

async def busca_pokemon_kanto(): #funcao para buscar pokemon na regiao de kanto
    await asyncio.sleep(random.uniform(1, 5))  # Simula um tempo de espera aleatório entre 1 e 5 segundos
    pokemon_encontrado_kanto = random.choice(POKEMONS_KANTO) #Escolhe um pokemon aleatorio da lista de pokemons de kanto
    return pokemon_encontrado_kanto

async def busca_pokemon_johto(): #funcao para buscar pokemon na regiao de johto
    await asyncio.sleep(random.uniform(1, 5))  # Simula um tempo de espera aleatório entre 1 e 5 segundos
    pokemon_encontrado_johto = random.choice(POKEMONS_JOHTO) #Escolhe um pokemon aleatorio da lista de pokemons de johto
    return pokemon_encontrado_johto

async def busca_pokemon_hoenn(): #funcao para buscar pokemon na regiao de hoenn
    await asyncio.sleep(random.uniform(1, 5))  # Simula um tempo de espera aleatório entre 1 e 5 segundos
    pokemon_encontrado_hoenn = random.choice(POKEMONS_HOENN) #Escolhe um pokemon aleatorio da lista de pokemons de hoenn
    return pokemon_encontrado_hoenn

async def main(): #funcao principal para executar a busca por pokemons nas regioes de kanto, johto e hoenn
    limpar_tela()
    print("Iniciando a busca por Pokémons...\n")
    inicio = time.perf_counter()
    resultado = await asyncio.gather(
        busca_pokemon_kanto(),
        busca_pokemon_johto(),
        busca_pokemon_hoenn()

    )
    fim = time.perf_counter()
    tempo_total = fim - inicio
    print("========== Pokemon encontrado ==========\n")
    print(f"Kanto: {resultado[0]}")
    print(f"Johto: {resultado[1]}")
    print(f"Hoenn: {resultado[2]}\n")
    print(f"Tempo gasto: {tempo_total:.2f} segundos\n")



if __name__ == "__main__":
    asyncio.run(main())