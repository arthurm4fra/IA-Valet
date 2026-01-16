from premissas import Premissas
from ambiente import Ambiente
import renderiza

import pygame
import os
import pickle

ambiente = Ambiente()
premissas = Premissas()

imagem_fundo = pygame.image.load(premissas.caminho_imagem_fundo)
imagem_carro = pygame.image.load(premissas.caminho_imagem_carro)

#print(imagem_carro.get_size())

pygame.init()
screen = pygame.display.set_mode(premissas.tamanho_janela)
#screen.fill((0 , 0 , 0),screen)

if os.path.exists("mapa.pkl"):

    with open("mapa.pkl" , "rb") as m:

        ambiente.mapa = pickle.load(m)

rodar = True
carros = []
while rodar:

    renderiza.renderizar(screen , ambiente.mapa , carros)
    pygame.draw.circle(screen , premissas.cor_alvo , (premissas.posicao_alvo_x , premissas.posicao_alvo_y) , premissas.raio_alvo)
    pygame.display.flip()

    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            pygame.quit()
            print("Janela fechada!")
            rodar = False

            