def analisar_resultado(jogada_computador, jogada_usuario):
    opcoes = {
        1: 'PEDRA',
        2: 'PAPEL',
        3: 'TESOURA'
    }

    usuario = opcoes.get(jogada_usuario)
    computador = jogada_computador.upper()

    print(f'Computador jogou {computador.capitalize()}')
    print(f'Você jogou {usuario.capitalize()}')
    print('=======================')

    if usuario == computador:
        print('EMPATE!!!')
        return

    regras = {
        'PEDRA': 'TESOURA',
        'TESOURA': 'PAPEL',
        'PAPEL': 'PEDRA'
    }

    if regras[usuario] == computador:
        print('VOCÊ GANHOU!!!')
    else:
        print('O COMPUTADOR GANHOU!!!')
