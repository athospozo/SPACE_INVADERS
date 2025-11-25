from PPlay.sprite import *
from pontuacao import *
import random
import pygame

#vidas comeca em 1 e aumenta conforme o jogador avanca nas fases
def preenche_mat (janela_largura, vidas):

    matriz = []
    #criacao das linhas
    for i in range (6):
        aux = []
        #criacao das colunas
        for j in range (5):
            inimigo = Sprite("artes/monstro.png")
            inimigo.image = pygame.transform.scale(inimigo.image, (40, 40))
            inimigo.width, inimigo.height = 40, 40
            inimigo.x = janela_largura - ((1.4*inimigo.width + inimigo.width/2)*j + 70)
            inimigo.y = (1.4*inimigo.width + inimigo.width/2)*i + 30
            aux.append([inimigo, vidas])
        matriz.append(aux)

    return matriz

def print_mat (matriz):

    for linha in matriz:
        for monstro in linha:
            monstro[0].draw()

def movimento (matriz, bateu, vel_vertical, vel_horizontal, folga, janela, vidas):

    if matriz == []:
        vidas *= 2
        matriz = preenche_mat (janela.width, vidas)
    
    for y in matriz:
        for domal in y:
            #colisao com as bordas da janela
            if bateu:
                domal[0].y += (vel_vertical*janela.delta_time()) + folga #movimento vertical
                domal[0].x -= vel_horizontal*domal[1]*janela.delta_time() #movimento horizontal

            else:
                domal[0].y += (vel_vertical*janela.delta_time()) 

    bateu = False
    return bateu, matriz, vidas

def colidiu (matriz_monstros, vel_vertical, folga, janela, bateu):

    for linha in matriz_monstros:
            for monstro in linha:
                if (monstro[0].y + monstro[0].height >= janela.height) or (monstro[0].y <= 0):
                    bateu = True
                    return -vel_vertical, -folga, bateu
    
    return vel_vertical, folga, bateu

def limites_matriz(matrizmonstros):

	listaX = []
	listaY = []
    
	for linha in matrizmonstros: 
		for monstro in linha:
			listaX.append(monstro[0].x)
			listaY.append(monstro[0].y)
	
	minX = min(listaX)
	maxX = max(listaX) + 50
	minY = min(listaY)
	maxY = max(listaY) + 50
	
	return minX, maxX, minY, maxY

def acerto_matriz (listatiros, matriz, nivel, pontos, janela):
    minX, maxX, minY, maxY = limites_matriz(matriz)
    for tiro in listatiros:
        if (tiro.x >= minX and tiro.x <= maxX) and (tiro.y >= minY and tiro.y <= maxY):
            for linha in matriz:
                for monstro in linha:
                    if tiro.collided_perfect(monstro[0]):
                        pontos += pontuacao(monstro[0].x, minX, nivel, janela)   
                        linha.remove(monstro)
                        listatiros.remove(tiro)
                if (linha == []):
                    matriz.remove(linha)
                        
    return listatiros, matriz, pontos

def tiros_matriz (matriz, tirosmatriz):

    x = []
    while (x == []):
        x = random.choice (matriz) #escolhe umalinha aleatoria, mas ela nao pode estar vazia
    y = random.choice (x)

    tiro = Sprite("artes/tiroinimigo.png")
    tiro.x = y[0].x
    tiro.y = y[0].y + (y[0].height - tiro.height)/2

    tirosmatriz.append(tiro)
    return tirosmatriz

def atualizacao_tiros (tirosmatriz, janela, nivel):
    for tiro in tirosmatriz:
        tiro.draw()
        tiro.x -= 50*nivel * janela.delta_time()
        if tiro.x < 0:
            tirosmatriz.remove(tiro)

    return tirosmatriz