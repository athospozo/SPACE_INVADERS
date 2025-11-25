from PPlay.keyboard import *
from PPlay. sprite import *
from PPlay.window import *
from PPlay.mouse import *
from matriz import *
from PPlay.gameimage import *
from principais import limbo
from nave import *
from ranking import preeenche_ranking
import os 

#basicos
rato = Mouse()
teclado = Keyboard()
janela = Window(1500, 750)
fundo = GameImage("artes/fundo.png")

def posicao_centralx (spritex, janelax):
    return (janelax - spritex)/2

def posicao_centraly (spritey, janelay):
    return (janelay - spritey)/2

def jogo (nivel, JOGAR, MENU, LIMBO):
    #nave
    jogador = nave(janela)
    pontos = 0

    #monstros
    vidas = 1
    matriz_monstros = []
    tirosmatriz = []
    aux = 20
    matriz_monstros = preenche_mat(janela.width, vidas)
    vel_vertical = 100
    vel_horizontal = 4600
    bateu = False
    folga = 5

    cronometro = 0
    soma = 0
    fps = 60

    while True:

        fundo.draw()
        #fps
        tempo = janela.delta_time()
        soma += tempo
        aux -= tempo * 20
        cronometro += 1

        if (cronometro % 150 == 0):
            fps = cronometro/soma
            fps = fps // 1
            cronometro = 0
            soma = 0

        janela.draw_text (f"FPS = {fps}", 30, 30, 12, ([255,255,255]))
        janela.draw_text (f"SUA PONTUACAO É: {pontos}", janela.width/2, 30, 12, ([255,255,255]))
        
        #painel jogador
        jogador.mecanica_nave (teclado, janela, nivel)

        #mecanica lista de tiros 
        jogador.tiros (janela, teclado, nivel)
        jogador.colisao_tiros (tirosmatriz, janela)

        #matriz mpnstros e colisoes
        if (cronometro % 10 == 0):
            vel_vertical, folga, bateu = colidiu (matriz_monstros, vel_vertical, folga, janela, bateu)

        bateu, matriz_monstros, vidas = movimento (matriz_monstros, bateu, vel_vertical, vel_horizontal,
                                                          folga, janela, vidas)
        
        if (cronometro % 5 == 0):
            jogador.listatiros, matriz_monstros, pontos = acerto_matriz (jogador.listatiros, matriz_monstros,
                                                                         nivel, pontos, janela)
        
        if (aux <= nivel):
            tirosmatriz = tiros_matriz (matriz_monstros, tirosmatriz)
            aux = 20

        tirosmatriz = atualizacao_tiros (tirosmatriz, janela, nivel)

        print_mat (matriz_monstros)

        #retorna menu
        if teclado.key_pressed("ESC") or jogador.vida == 0:
            if jogador.vida == 0:
                os.system('cls')
                preeenche_ranking(pontos)

            JOGAR = False
            MENU = True

            return JOGAR, MENU, LIMBO, pontos
        
        janela.update()