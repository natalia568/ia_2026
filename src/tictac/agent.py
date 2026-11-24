""" Agent Minimax.

Mòdul en el qual es desenvolupa un agent Minimax amb poda alfa-beta per resoldre el problema del
Tic Tac Toe.

Creat per: Miquel Miró Nicolau (UIB), 2024

"""
"""
Percepcions:
    ClauPercepcio.LLOC
    ClauPercepcio.QUICA_ESQ
    ClauPercepcio.LLOP_ESQ
    ClauPercepcio.QUICA_DRETA
    ClauPercepcio.LLOP_DRETA

Accions:
    AccionsBarca.MOURE, (nombre_de_quiques, nombres_de_llop)
    AccionsBarca.ATURA
"""
from iaLib import agent
from tictac.estat import Estat



class Agent(agent.Agent):
    def __init__(self, poda = False):
        super(Agent, self).__init__(long_memoria=1)
        self.__visitats = None
        self.__cami_exit = None
        self.__poda = poda

    def cerca(self, estat: Estat, alpha, beta, torn_max=True):
        
        if evaluar(estat, torn_max) != None:
            return estat
        puntuacio_fills = []
        for fill in estat.generar_fills():
            puntuacio = cerca(estat_fill, not torn_max)
            if torn_max:
                alpha = max(alpha, puntuacio)
            else:
                beta = min(beta, puntuacio)
            puntuacio_fills.append(puntuacio)
            if alpha >= beta:
                break
            if torn_max:
                return max(puntuació_fills)
            else:
                return min(puntuació_fills)
    def evaluar(estat, jugador):
        if estat.meta():
            return puntuacio(jugador)


    def actua(self, percepcio):
        return "E"
