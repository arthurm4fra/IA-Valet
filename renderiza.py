from premissas import Premissas
from carrega_mapa_e_carro import Ativos

import pygame
import numpy as np

premissas = Premissas()
ativos = Ativos()
branco = (255 , 255 , 255)
vermelho = (255 , 0 , 0)
cores = [branco , branco , branco , branco]

def renderizar(screen , mapa , carros):

    _mapa_surface = mapa_para_surface(mapa)
    screen.blit(_mapa_surface, (0, 0))

    for carro in carros:
    
        imagem = pygame.transform.rotate(ativos.imagem_carro , -carro.angulo)
        screen.blit(imagem , (carro.posicao_x , carro.posicao_y))
        pygame.draw.circle(screen , (255 , 0 ,0) , (premissas.posicao_alvo_x , premissas.posicao_alvo_y) , premissas.raio_alvo)

    cores = [branco , branco , branco , branco]
    acao = carros[0].mostra_acao()
    cores[acao] = vermelho
    pygame.draw.circle(screen , cores[0] , (570 , 100) , premissas.raio_alvo)
    pygame.draw.circle(screen , cores[1] , (570 , 125) , premissas.raio_alvo)
    pygame.draw.circle(screen , cores[2] , (570 , 150) , premissas.raio_alvo)
    pygame.draw.circle(screen , cores[3] , (570 , 175) , premissas.raio_alvo)
    pygame.display.flip()

    return

def renderizar_mapa(screen , mapa):

    premissas.tamanho_janela[1]

    for i in range(premissas.tamanho_janela[1]):

        for j in range(premissas.tamanho_janela[0]):

            if mapa[i , j] == 1:

                cor = (255,255,255)

            if mapa[i , j] == 0:

                cor = (0,0,0)

    retangulo = pygame.Rect(0 , 0 , premissas.tamanho_janela[0] , premissas.tamanho_janela[1])

    pygame.draw.rect(screen , cor , retangulo)

def mapa_para_surface(mapa):

    img = (mapa * 255).astype(np.uint8)
    rgb = np.stack([img, img, img], axis=-1)

    surf = pygame.surfarray.make_surface(rgb.swapaxes(0, 1))

    return surf.convert()