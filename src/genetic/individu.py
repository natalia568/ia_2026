import json
import random
import string
from importlib.resources import files

ALFABET = list(string.ascii_lowercase)
LONG_ALFABET = len(ALFABET)

class individu: 
    def __init__(self, cromosoma=None):
       if cromosoma is None:
            self.cromosoma = ALFABET[:]
            random.shuffle(self.cromosoma)
       else: 
            self.cromosoma = cromosoma[:]
        

    def combimacio(self, altre):
        pos = random.randint(0,LONG_ALFABET-1)

        cromosoma_part1 = self.cromosoma[:pos]

        for i in altre.cromosoma:
            if i not in cromosoma_part1: 
                cromosoma_part1.append(i)

        return individu(cromosoma_part1)      
     
            
    def mutacio(self):
        pos1 = random.randint(0,LONG_ALFABET-1)
        pos2 = random.randint(0,LONG_ALFABET-1)

        aux1 = self.cromosoma[pos1]
        aux2 = self.cromosoma[pos2]

        self.cromosoma[pos1] = aux2
        self.cromosoma[pos2] = aux1



    