from PPlay.keyboard import *
from PPlay.window import *
from PPlay.gameimage import *
from PPlay.mouse import *
from datetime import date
import os

#basicos
rato = Mouse()
teclado = Keyboard()
janela = Window(1500, 750)
fundo = GameImage("artes/fundo.png")

#funcao para ser chamaada ao final de cada partida
def preeenche_ranking(pontos):
    nome = input("Digite seu nome: ")
    with open ("arquivos/ranking.csv", "a") as arq:
        arq.write(f"{nome},{pontos},{date.today()}\n")

def top10():

    with open ("arquivos/ranking.csv", "r") as arq:
        lista_checagem = [] 
    caminho = "arquivos/ranking.csv"

    if os.path.exists(caminho):
        with open(caminho, "r") as arq:
            linhas = arq.readlines()

            for linha in linhas:
                partes = linha.strip().split(",")
                if len(partes) == 3:
                    nome = partes[0]
                    try:
                        pontos = int(partes[1])
                    except:
                        pontos = 0
                    data = partes[2]
                    lista_checagem.append([nome, pontos, data])

    # Preenche se tiver menos de 10
    while len(lista_checagem) < 10:
        lista_checagem.append(["---", 0, "--/--/----"])

    lista_checagem.sort(key=lambda x: x[1], reverse=True)

    return lista_checagem[:10]

def ranking(RANKING, MENU):

    top_10 = top10()
    while True:
        fundo.draw()
        
        janela.draw_text(f"---TOP 10---", 30, 30, 12, ([255,255,255]))

        for i in range (10):
            janela.draw_text(f"#{i+1} NOME: {top_10[i][0]} || PONTOS: {top_10[i][1]} || DATA: {top_10[i][2]}", 30, 30 + 30*(i+1), 12, ([255,255,255]))

        janela.update()
        if teclado.key_pressed("ESC"):
            RANKING = False
            MENU = True
            return RANKING, MENU