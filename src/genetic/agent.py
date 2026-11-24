""" Solució a la decodificació d'una cadena de caràcters emprant algoritmes genètics.

Author: Miquel Miró Nicolau (UIB), 2026
"""

from iaLib import agent
from tqdm import tqdm
from genetic.individu import individu
from genetic  import nlp
import random

MIDA_POBLACIO = 100
GENERACIONS = 100
RATI_MUTACIO = 100

class Genetic(agent.Agent):
    
    def __init__(self):
        super().__init__(long_memoria=1)

    def pinta(self, display):
        print(self._posicio_pintar)
    
    """• Generar una poblaci´o inicial aleat`oria d’individus.
    • Iterar durant un nombre de generacions, avaluant, seleccionant, creuant i mutant els individus.
    • Aturar l’execuci´o quan es compleixi un criteri d’aturada (nombre m`axim de
    generacions o abs`encia de millora) i retornar el text desxifrat de la millor clau.
    • Estudiar l’efecte dels par`ametres (mida de la poblaci´o, nombre de generacions
    i r`atio de mutaci´o) sobre la qualitat de la soluci´o i el temps d’execuci´o"""
    def actua(self, percepcio: dict) -> tuple[str, (int, int)]:
        text = percepcio["text"]
        poblacio= []

        # Generar una població aleatòria d'individus
        for i in range(MIDA_POBLACIO):
            poblacio.append(individu())

        # Iterar durant un nombre de generacions
        for generacio in tqdm(range(GENERACIONS)):

            # Ordenar de millor a pitjor segons el fitness
            poblacio.sort(key=lambda ind: self.fitness(ind, text))

            # Seleccionar la millor meitat de la població
            pares = poblacio[:MIDA_POBLACIO // 2]

            # Nova població
            nova_poblacio = []

            # Conservam el millor individu
            nova_poblacio.append(pares[0])

            # Crear fills fins recuperar la mida de població
            while len(nova_poblacio) < MIDA_POBLACIO:

                pare1 = random.choice(pares)
                pare2 = random.choice(pares)

                fill = pare1.combinacio(pare2)

                # Mutació
                if random.random() < RATI_MUTACIO:
                    fill.mutacio()

                nova_poblacio.append(fill)

            poblacio = nova_poblacio

        # Tornar a ordenar després de la darrera generació
        poblacio.sort(key=lambda ind: self.fitness(ind, text))

        # Millor individu
        millor = poblacio[0]

        # Retornar el text desxifrat
        return millor.desxifra(text)

    def fitness(self, ind, text):
        text_descifrat= ind.desxifra(text)
        bigrames= nlp.calcular_bigrames_lletres(text_descifrat)