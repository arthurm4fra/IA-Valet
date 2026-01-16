from premissas import Premissas

import math

premissas = Premissas()

class Carro:

    def __init__(self):
        
        #informações de interação com o ambiente
        self.velocidade_x = 0.0
        self.velocidade_y = 0.0
        self.velocidade_angular = 0.0
        self.posicao_x = premissas.posicao_inicial_carro[0]
        self.posicao_y = premissas.posicao_inicial_carro[1]
        self.angulo = 0.0
        self.sensores = []

        self.nota = None

        self.bateu = False

    def anda(self):

        self.angulo = self.angulo + self.velocidade_angular * premissas.dt
        self.posicao_x = self.posicao_x + self.velocidade_x * premissas.dt
        self.posicao_y = self.posicao_y + self.velocidade_y * premissas.dt

    def obedece_comando(self , comando):

        if comando == 0:#parado

            self.velocidade_x = 0
            self.velocidade_y = 0
            self.velocidade_angular = 0.0

        if comando == 1:#frente

            self.velocidade_x = premissas.velocidade_linear_padrao * math.cos(math.radians(self.angulo))
            self.velocidade_y = premissas.velocidade_linear_padrao * math.sin(math.radians(self.angulo))
            self.velocidade_angular = 0.0

        if comando == 2:#frente - direita

            self.velocidade_x = premissas.velocidade_linear_padrao * math.cos(math.radians(self.angulo))
            self.velocidade_y = premissas.velocidade_linear_padrao * math.sin(math.radians(self.angulo))
            self.velocidade_angular = -premissas.velocidade_angular_padrao

        if comando == 3:#frente - esquerda

            self.velocidade_x = premissas.velocidade_linear_padrao * math.cos(math.radians(self.angulo))
            self.velocidade_y = premissas.velocidade_linear_padrao * math.sin(math.radians(self.angulo))
            self.velocidade_angular = premissas.velocidade_angular_padrao

    def mostra_acao(self):

        if self.velocidade_angular > 0:

            return 3
        
        elif self.velocidade_angular < 0:

            return 2
        
        elif self.velocidade_angular == 0 and self.velocidade_x == 0:

            return 0
        
        else:

            return 1