from services.computer_services import jogada_computador

def analisar_resultado(jogada_computador):
    if jogada_computador == 'Pedra'.upper:
        print('Usuario jogou pedra')
    if jogada_computador == 'Papel'.upper:
        print('Usuario jogou papel')
    if jogada_computador == 'Tesoura'.upper:
        print('Usuario jogou tesoura')
