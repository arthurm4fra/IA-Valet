from premissas import Premissas

import os
import pickle
import math
import torch

premissas = Premissas()

class Ambiente:

    def __init__(self):

        self.mapa = None

        if os.path.exists("mapa.pkl"):

            with open("mapa.pkl" , "rb") as m:

                self.mapa = pickle.load(m)
                self.altura_mapa , self.largura_mapa = self.mapa.shape

        else:

            raise FileNotFoundError("Arquivo do mapa não foi carregado")
        
    def testa_colisao(self , carro):

        if int(carro.posicao_y) <= premissas.borda_mapa or int(carro.posicao_x) <= premissas.borda_mapa or int(carro.posicao_y) >= self.altura_mapa - premissas.borda_mapa or int(carro.posicao_x) >= self.largura_mapa - premissas.borda_mapa:

            return True

        angulos = premissas.angulos_colisao
        distancias = []

        for angulo in angulos:

            distancias.append(self.mede_distancia_ate_proximo_obtaculo(carro , angulo))

        if min(distancias) < premissas.limite_colisao:

            return True
            
        else:
        
            return False
        
    def ler_sensores(self , carro):

        sensores = []

        dx = premissas.posicao_alvo_x - carro.posicao_x
        dy = premissas.posicao_alvo_y - carro.posicao_y

        angulo_para_alvo = math.degrees(math.atan2(dy,dx))

        diferenca_angular = angulo_para_alvo - carro.angulo

        diferenca_angular_normalizada = (diferenca_angular + 180) % 360 - 180.0

        diagonal = math.hypot(self.altura_mapa , self.largura_mapa)

        dx_normalizado = (premissas.posicao_alvo_x - carro.posicao_x) / diagonal
        dy_normalizado = (premissas.posicao_alvo_y - carro.posicao_y) / diagonal


        for angulo_relativo in premissas.angulos_relativos_sensores:

            distancia = self.mede_distancia_ate_proximo_obtaculo(carro , angulo_relativo)

            distancia_normalizada = distancia / diagonal

            sensores.append(distancia_normalizada)

        sensores.append(dx_normalizado)
        sensores.append(dy_normalizado)
        sensores.append(math.cos(math.radians(diferenca_angular_normalizada)))
        sensores.append(math.sin(math.radians(diferenca_angular_normalizada)))

        sensores = torch.tensor(sensores , dtype=torch.float32).unsqueeze(0)

        return sensores
    
    def calcula_nota(self , carro):

        return min(premissas.maxima_recompensa_por_aproximacao , premissas.maxima_recompensa_por_aproximacao / (math.hypot(carro.posicao_x - premissas.posicao_alvo_x , carro.posicao_y - premissas.posicao_alvo_y) + 1e-6))
    
    def mede_distancia_ate_proximo_obtaculo(self , carro , angulo_relativo):

        x = carro.posicao_x
        y = carro.posicao_y
        alpha = carro.angulo
        alpha = alpha + angulo_relativo
        passo = premissas.passo_do_sensor
        colisao = False
        
        i = 0

        while not colisao and i <= premissas.passos_maximos_sensor:

            x = x + passo * math.cos(math.radians(alpha))
            y = y + passo * math.sin(math.radians(alpha))

            i += 1

            if self.testa_colisao_objeto(x , y):

                colisao = True

        return math.hypot(carro.posicao_x - x , carro.posicao_y - y)

    def testa_colisao_objeto(self , x , y):

        if self.mapa[ round(y) , round(x)] == 1:

            return True
        
        else:

            return False