from PPlay.sprite import *
from PPlay.keyboard import *
from PPlay.window import *
from PPlay.animation import *
from PPlay.gameimage import *
import pygame

class nave:
    def __init__(self, janela):
        self.anim_nave = Animation("artes/nave2.png", 2)
        self.anim_pisca = Animation("artes/navepisca.png", 2)
        #definicao dos tamanhos 
        self.width = janela.width/22
        self.height = janela.height/12

        self.anim_nave.image = self.anim_pisca.image = pygame.transform.scale (self.anim_nave.image, (self.width*2, self.height))
        self.anim_nave.width = self.anim_pisca.width = self.width
        self.anim_nave.height = self.anim_pisca.height = self.height

        self.anim_nave.set_total_duration (1000)
        self.anim_pisca.set_total_duration (1000)

        self.x = janela.width/20
        self.y = janela.height/2 - self.height/2 
        self.velocidade = 1000
        self.vida = 3
        self.pisca = 1
        self.teste = 0
        self.atual = self.anim_nave

        self.listatiros = []
        self.marcador = 0

    def tiros (self, janela, teclado, nivel):
        #cria tiro
        if (teclado.key_pressed ("SPACE") and self.marcador >= nivel):
            tiro = Sprite("ARTES/tiro.png")
            tiro.x = self.x + self.width
            tiro.y = self.y + (self.height - tiro.height)/2
            self.listatiros.append(tiro)
            self.marcador = 0

        #mecanica controle de tiros e velocidade dos tiros e interacao com monstros
        for tiro in self.listatiros:
            tiro.draw()
            tiro.x += (2.5*self.velocidade)/nivel * janela.delta_time()
            if tiro.x > janela.width:
                self.listatiros.remove(tiro)

        self.marcador += janela.delta_time() * 10

    def mecanica_nave (self, teclado, janela, nivel):

        if ((teclado.key_pressed("W") or teclado.key_pressed("UP")) and self.y >= 0):
            self.y -= (self.velocidade/nivel) * janela.delta_time()
        if ((teclado.key_pressed("S") or teclado.key_pressed("DOWN")) and self.y + self.height <= janela.height):
            self.y += (self.velocidade/nivel) * janela.delta_time()

        self.atual.set_position(self.x, self.y)
        self.atual.update()

        if self.pisca < 1:
            self.pisca += janela.delta_time()/2
            self.teste += 5
            if self.teste % 20 == 0:
                self.atual.draw()
        else:
            self.atual.draw()

        #tentativa a ser consertada
        '''
        if (self.pisca < 1):
            self.atual = self.anim_pisca
            self.pisca += janela.delta_time()/5
        else:
            self.atual = self.anim_nave
    
        self.atual.set_position (self.x, self.y)

        self.atual.update()

        self.atual.draw()
'''

        janela.draw_text(f"Vida: {self.vida}", 1300, 30, 20, ([255,255,255]))

    #colisao tiros monstros com nave
    def colisao_tiros(self, lista_de_tiros, janela):
        for tiros in lista_de_tiros:
            if (self.atual.collided(tiros)) and self.pisca >= 1:
                self.y = janela.height/2 - self.height/2 
                self.vida -= 1
                self.pisca = 0
                lista_de_tiros.remove(tiros)