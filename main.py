from views.menus import menu_principal, regras, limpar_terminal, jokenpo
from services.player_services import opcoes_jogadas
from services.computer_services import jogada_computador
from services.game_logic import analisar_resultado
import os

limpar_terminal()
menu_principal()
escolha = int(input('Escolha: '))

if escolha == 1:
    limpar_terminal()
    opcoes_jogadas()
    opcao_escolhida = int(input('\nQual é a sua jogada? '))
    print('========================')
    jokenpo()
    print('=======================')
    analisar_resultado(jogada_computador(), opcao_escolhida)
    print('=======================')
elif escolha == 2:
    limpar_terminal()
    regras()
else:
    limpar_terminal()
    print('Error')