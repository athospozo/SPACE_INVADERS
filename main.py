from PPlay.window import *
from PPlay.sprite import *
from principais import *
from jogar import * 
from ranking import *

#variaveis booleanas
JOGAR = False
DIFICULDADE = False
SAIR = False
MENU = True
RANKING = False
LIMBO = False

#nivel de dificuldade, se  nao escolhido o padrao é comecar facil
nivel = 5
pontos = 0

while True:

    janela.set_title("SPACE INVADERS - ATHOS")

    if SAIR:
        janela.close()

    if JOGAR:
        JOGAR, MENU, LIMBO, pontos = jogo (nivel, JOGAR, MENU, LIMBO)
        
    if DIFICULDADE:
        DIFICULDADE, JOGAR, MENU, nivel = dificuldade(DIFICULDADE, JOGAR, MENU, nivel)

    if MENU:
        JOGAR, DIFICULDADE, SAIR, MENU, RANKING = menu(JOGAR, DIFICULDADE, SAIR, MENU, RANKING)
    
    if RANKING:
        RANKING, MENU = ranking(RANKING, MENU)

    if LIMBO:
        LIMBO, MENU = limbo (LIMBO, MENU, pontos)

    janela.update()