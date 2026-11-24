
from tictac import victoria 

class Estat: 
    def __init__(self, tauler, mida, torn ="0", dificultat=4, cami=None):
        self.tauler = [fila[:] for fila in tauler]
        self.mida = mida
        self.torn = torn
        self.dificultat = dificultat
        self.cami = [] if cami is None else cami [:]

    def __hash__(self):
        return hash((
            tuple(tuple(fila) for fila in self.tauler),
            self.torn
        ))
    def __eq__(self, other):
        return (
            self.tauler == other.tauler
            and self.torn == other.torn
        )
    def transicio(self, accio):
        x,y = posicio

        # Comprovar que la posició està dins el taulell
        if not (0 <= x < self.mida[0] and 0 <= y < self.mida[1]):
            return None, false

        #Comaprovar que la posició està buida
        if self.tauler[x][y] != " ":
            return None, false

        # Crear un nou estat amb la nova posició
        nou_estat = Estat(
            self.tauler,
            self.mida,
            self.torn, 
            self.dificultat,
            self.cami
        )    
        # Colocar la ficha del turno actual
        nou_estat.tauler[x][y] = self.torn

        #Guardar la acción en el camino 
        nou_estat.cami.append((self.torn, (x,y)))   

        # Cambiar el turno
        if self.torn == "0":
            nou_estat.torn = "X"
        elif self.torn == "X":
            nou_estat.torn = "0"
        else:
            return None, false

        #Devolver el nuevo estado 
        return nou_estat, True
    
    def generar_fills(self):
        estats_generats = []
        for x in range(self.mida[0]):
            for y in range(self.mida[1]):
                if self.tauler[x][y] == " ":
                    estat_generats, es_legal =  self.transicio((x,y))
                    if es_legal:
                        estat_generats.append(estat_generats )
            return estats_generats
        

    def es_meta(self) -> bool:


