import random 
import string

ALFABET = list(string.ascii_lowercase)
LONG_ALFABET = len(ALFABET)

class individu:
    def __init__(self, cromosoma=None):
        if cromosoma == None:
            self.cromosoma = ALFABET[:]
            random.shuffle(self.cromosoma)
        else:
            self.cromosoma = cromosoma[:]

    def mutacio(self):
        pos1 = random.randint(0,LONG_ALFABET-1)
        pos2 = random.randint(0,LONG_ALFABET-1)

        auxiliar1 = self.cromosoma[pos1]
        auxiliar2 = self.cromosoma[pos2]

        self.cromosoma[pos1] = auxiliar2
        self.cromosoma[pos2] = auxiliar1

    def combinacio(self, altre: individu):
        pos = random.randint(0,LONG_ALFABET-1)
        cromosoma_part1 = self.cromosoma[:pos]
        for i in altre.cromosoma:
            if i not in cromosoma_part1:
                cromosoma_part1.append(i)
        
        return individu(cromosoma_part1)
    
    def desxifra(self, clau):
        text_descifrat = []
        for paraula in clau:
            paraula_descifrada = []

            for lletra in paraula:
                posicio = self.cromosoma.index(lletra)
                paraula_descifrada.append(ALFABET[posicio])
            text_descifrat.append("".join(paraula_descifrada))
        
        return " ".join(text_descifrat)

    def fitness(self, text):
        fitness = self.__fitness

        if fitness is None:
            # Create translation map
            decrypted = self.desxifra(text)
            prediccio = nlp.calcular_bigrames_lletres(decrypted)
            
            score = 0.0

            for bigrama, frequencia in prediccio.items():
                gt = 0
                if bigrama in self.BIGRAMES:
                    gt = self.BIGRAMES[bigrama] 
                
                score += abs(gt - frequencia)
            fitness = score
            self.__fitness = fitness
        
        return fitness
    
        def reset_fitness(self):
            self.__fitness = None