import os
import pygame

class Premissas:

    def __init__(self):

        #premissas de renderização
        self.posicao_inicial_carro = (100.0 , 200.0)
        self.proporcao_comprimento_carro_comprimento_tela = 0.1 #fração
        self.diretorio_imagens = "imagens"
        self.caminho_imagem_fundo = os.path.join(self.diretorio_imagens,"estacionamento.png")
        self.caminho_imagem_carro = os.path.join(self.diretorio_imagens,"carro.png")
        self.tamanho_janela = (626, 511) #shape da imagem original de fundo
        self.escala_carro = (120 , 120)
        self.dt = 1.0 / 60.0 #em segundos (assumindo 60 fps)
        self.modo_carregamento = "visual"
        self.cor_carro = (255,0,0)
        self.raio_carro = 20
        self.borda_mapa = 10

        #premissas de treinamento da RN
        self.tamanho_populacao = 1
        self.num_geracoes = 10
        self.posicao_alvo_x = 323
        self.posicao_alvo_y = 124
        self.raio_alvo = 10
        self.cor_alvo = (255,0,0)
        self.limite_colisao = 5

        #premissas de ambiente
        self.limiar_branco = 240 #do rgb
        #tamanho do mapa: (511 , 626) no terminal. Ou seja: 626 pixels em x e 511 em y

        #premissas de simulação
        self.passos_totais = 600 #dá um tempo de 10 segundos no modo visual
        self.velocidade_linear_padrao = 90.0 #pixels por segundo
        self.velocidade_angular_padrao = 35.0 #graus por segundo
        self.angulos_relativos_sensores = [90.0 , 30.0 , 0.0 , -30.0 , -90.0]
        self.passo_do_sensor = 0.5
        self.passos_maximos_sensor = 600
        self.maxima_recompensa_por_aproximacao = 1000.0
        self.renderizar = True

        #premissas SENSÍVEIS
        self.num_acoes = 4
        self.num_sensores = 9
        self.num_neuronios_ocultos = 32

        self.angulos_colisao = []
        a = 0
        while a < 360:

            self.angulos_colisao.append(a)

            a += 10