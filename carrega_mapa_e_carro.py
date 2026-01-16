from premissas import Premissas

from PIL import Image
import numpy as np
import pickle
import pygame

premissas = Premissas()
pygame.init()
pygame.display.set_mode((1, 1))  # janela invisível na prática

class Ativos:

    def __init__(self):

        self.imagem_carro = pygame.image.load(premissas.caminho_imagem_carro)
        self.imagem_carro = pygame.transform.smoothscale(self.imagem_carro , premissas.escala_carro)
        self.imagem_carro.convert_alpha()

if __name__ == "__main__":
        
    premissas = Premissas()

    imagem = Image.open(premissas.caminho_imagem_fundo).convert("L")
    matriz = np.array(imagem)

    mapa = (matriz >= premissas.limiar_branco).astype(np.uint8)

    with open("mapa.pkl" , "wb") as m:

        pickle.dump(mapa , m)
        print(mapa.shape)