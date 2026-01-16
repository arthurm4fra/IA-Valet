from premissas import Premissas
from carro import Carro
from rede_neural import RedeNeural
from ambiente import Ambiente
import renderiza
import time

import torch
import pygame

def __main__():

    premissas = Premissas()
    ambiente = Ambiente()
    carros = []
    redes = []
    rn = RedeNeural()

    carros_batidos = 0
    passos = 0
    parar = False

    if premissas.renderizar:

        pygame.init()
        screen = pygame.display.set_mode(premissas.tamanho_janela)

    comando = 0

    while not parar:

        for event in pygame.event.get():
        
            if event.type == pygame.QUIT:
                pygame.quit()
                print("Janela fechada!")
                rodar = False

        if not parar and passos == 0:

            for i in range(premissas.tamanho_populacao):

                carros.append(Carro())
                passos += 1

            for i in range(premissas.passos_totais):

                for event in pygame.event.get():

                    if event.type == pygame.QUIT:
                        pygame.quit()
                        print("Janela fechada!")

                        return

                if premissas.renderizar:
                    time.sleep(premissas.dt)

                for j in range(premissas.tamanho_populacao):

                    if carros[j].bateu == False:

                        carros[j].sensores = ambiente.ler_sensores(carros[j])

                        comando = rn(carros[j].sensores)

                        comando = torch.argmax(comando , 1)
                        comando = comando.item()

                        print(comando)

                        carros[j].obedece_comando(comando)
                        carros[j].anda()

                        if ambiente.testa_colisao(carros[j]):

                            carros[j].bateu = True
                            print(f"Carro {j} bateu!")
                            carros_batidos += 1
                            
                if premissas.renderizar:

                    renderiza.renderizar(screen , ambiente.mapa , carros)

                    if carros_batidos == len(carros):

                        print("Todos os carros bateram!")
                        break

            for j in range(premissas.tamanho_populacao):

                carros[j].nota = ambiente.calcula_nota(carros[j])
                print(f"Nota do carro {j}: " , carros[j].nota)

    return 0

if __name__ == "__main__":

    __main__()