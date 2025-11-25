from matriz import *

def pontuacao (bateu_x, minX, nivel, janela):
    pontos = (15//nivel)
    bonus2 = 0 #ou seja, no facil o minimo sao 3 pontos, no medio 2 e no dificil 1
    bonus1 = (bateu_x - minX)%10 #bonus de pontos conforme a posicao do monstro acertado
    if (minX >= janela.width - janela.width/3):
        bonus2 = (bateu_x)//1000 #bonus de acordo com a distancia da matriz pra (0,y)
    return int(pontos + bonus1 + bonus2)