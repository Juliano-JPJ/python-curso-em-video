#DESAFIO 45 - Crie um programa que faça o computador jogar Jokenpô com você

from random import randint

numeroJogador = int(input('Digite um número entre 1 e 3, sendo \n'
                          '[1] Pedra \n'
                          '[2] Tesoura \n'
                          '[3] Papel \n'
                          ''))

if numeroJogador < 1 or numeroJogador > 3:
    print('ERRO! Digite um número válido')
else:
    numeroComputador = randint(1, 3)
    if numeroComputador == 1:
        escolhaComputador = 'Pedra'
    elif numeroComputador == 2:
        escolhaComputador = 'Tesoura'
    else:
        escolhaComputador = 'Papel'

    if numeroJogador == 1:
        escolhaJogador = 'Pedra'
    elif numeroJogador == 2:
        escolhaJogador = 'Tesoura'
    else:
        escolhaJogador = 'Papel'

    print('Escolha jogador: {}'.format(escolhaJogador))
    print('Escolha computador: {}'.format(escolhaComputador))

    if escolhaComputador == 'Pedra' and escolhaJogador == 'Papel':
        print('O jogador venceu')
    elif escolhaComputador == 'Pedra' and escolhaJogador == 'Tesoura':
        print('O computador venceu')
    elif escolhaComputador == 'Tesoura' and escolhaJogador == 'Papel':
        print('O computador venceu')
    elif escolhaComputador == 'Tesoura' and escolhaJogador == 'Pedra':
        print('O jogador venceu')
    elif escolhaComputador == 'Papel' and escolhaJogador == 'Pedra':
        print('O computador venceu')
    elif escolhaComputador == 'Papel' and escolhaJogador == 'Tesoura':
        print('O jogador venceu')
    else:
        print('Empate!')
