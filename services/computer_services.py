import random

opcoes_jogadas = ['Pedra', 'Papel', 'Tesoura']

def jogada_computador():
    jogada = random.choice(opcoes_jogadas)
    return jogada.upper()

