from premissas import Premissas

import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F

premissas = Premissas()

class RedeNeural(nn.Module):

    def __init__(self):

        super().__init__()

        self.camada_oculta_1 = nn.Linear(premissas.num_sensores , premissas.num_neuronios_ocultos)
        self.camada_oculta_2 = nn.Linear(premissas.num_neuronios_ocultos , premissas.num_neuronios_ocultos)
        self.saida = nn.Linear(premissas.num_neuronios_ocultos , premissas.num_acoes)

    def forward(self , sensores):#nome padrão pytorch

        comando = F.relu(self.camada_oculta_1(sensores))
        comando = F.relu(self.camada_oculta_2(comando))
        comando = self.saida(comando)

        return comando

