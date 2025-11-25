from PPlay.keyboard import *
from PPlay.sprite import *
from PPlay.window import *
from PPlay.gameimage import *
from PPlay.mouse import *
from ranking import preeenche_ranking

rato = Mouse()
teclado = Keyboard()

janela = Window(1500, 750)
fundo = GameImage("artes/fundo.png")

def posicao_central (spritex, janela):
    return (janela - spritex)/2

#essa funcao permite ao jogador escolher a dificuldade em que quer jogar
#ela comeca em facil: 5 unidades de tempo para poder atirar
#depois vai para medio: 10 unidades de tempo para atirar
#depois para dificil: 15 unidades de tempo para atirar
def dificuldade (DIFICULDADE, JOGAR, MENU, nivel):
    fundo.draw()
    facil = Sprite("ARTES/FACIL.png")
    medio = Sprite("ARTES/MEDIO.png")
    dificil = Sprite("ARTES/DIFICIL.png")
    facil.set_position(posicao_central(facil.width,janela.width), 100)
    medio.set_position(posicao_central(medio.width,janela.width), facil.y + 175)
    dificil.set_position(posicao_central(dificil.width,janela.width),medio.y + 175)
    facil.draw()
    medio.draw()
    dificil.draw()
    if rato.is_button_pressed(1) and (rato.is_over_object(facil) or rato.is_over_object(medio) or rato.is_over_object(dificil)):
        if rato.is_over_object(facil):
            nivel = 5
            JOGAR = True
            DIFICULDADE = False
        if rato.is_over_object(medio):
            nivel = 10
            JOGAR = True
            DIFICULDADE = False
        if rato.is_over_object(dificil):
            nivel = 15
            JOGAR = True
            DIFICULDADE = False
    if teclado.key_pressed("ESC"):
        DIFICULDADE = False
        MENU = True
    return DIFICULDADE, JOGAR, MENU, nivel

def menu(JOGAR,DIFICULDADE,SAIR,MENU,RANKING):
    fundo.draw()
    titulo = Sprite("ARTES/TITULO.png")
    jogar = Sprite("ARTES/jogar.png")
    dificuldade = Sprite("ARTES/DIFICULDADE.png")
    rank = Sprite("ARTES/RANKING.png")
    sair = Sprite("ARTES/SAIR.png")
    titulo.set_position(posicao_central(titulo.width,janela.width), 50)
    jogar.set_position(posicao_central(jogar.width,janela.width), titulo.y + 150)
    dificuldade.set_position(posicao_central(dificuldade.width,janela.width), jogar.y + 125)
    rank.set_position (posicao_central(rank.width,janela.width), dificuldade.y + 125)
    sair.set_position(posicao_central(sair.width,janela.width), rank.y + 125)
    titulo.draw()
    jogar.draw()
    dificuldade.draw()
    rank.draw()
    sair.draw()
    if rato.is_button_pressed(1) and rato.is_over_object(jogar):
        JOGAR = True
        MENU = False
    if rato.is_button_pressed(1) and rato.is_over_object(sair):
        SAIR = True
    if rato.is_button_pressed(1) and rato.is_over_object(dificuldade):
        DIFICULDADE = True
        MENU = False
    if rato.is_button_pressed(1) and rato.is_over_object(rank):
        RANKING = True
        MENU = False
    return JOGAR, DIFICULDADE, SAIR, MENU, RANKING

def limbo (LIMBO, MENU, pontos):
    fundo.draw()

    janela.draw_text("VOCÊ PERDEU!", janela.width/2 - 100, janela.height/2 - 50, 40, ([255,0,0]))
    janela.draw_text("DIGITE SEU NOME ", janela.width/2 - 200, janela.height/2 + 20, 20, ([255,255,255]))

    preeenche_ranking(pontos)

    if teclado.key_pressed("ESC"):
        LIMBO = False
        MENU = True

    return LIMBO, MENU