import os
import time

def limpar_terminal():
    os.system('cls')

def menu_principal():
    print("\n" + "=" * 30)
    print("        J O K E N P Ô        ")
    print("=" * 30)
    print("[1] Jogar")
    print("[2] Regras")
    print("[0] Sair")
    print("=" * 30)

def regras():
    print('🪨  📄 ✂️   Regras do Jokenpô (Pedra, Papel e Tesoura)\n')
    print('\033[1m1.\033[0m Pedra vence Tesoura')
    print('   → A pedra quebra a tesoura')
    print('\033[1m2.\033[0m  Tesoura vence Papel')
    print('   → A tesoura corta o papel.')
    print('\033[1m3.\033[0m  Papel vence Pedra')
    print('   → O papel embrulha a pedra.') 
    print('\033[1m4.\033[0m  Escolhas iguais resultam em empate')
    print('   → Pedra x Pedra, Papel x Papel, Tesoura x Tesoura.') 

def jokenpo():
    print('JO')
    time.sleep(1)
    print('KEN')
    time.sleep(1)
    print('PO!!!')
    
