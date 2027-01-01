#DESAFIO 68 - Faça um programa que jogue par ou ímpar com o computador. O jogo será interrompido quando o jogador
# PERDER, mostrando o total de vórias consecutivas que ele conquistou no final do jogo

from random import randint

print('VAMOS JOGADOR PAR OU ÍMPAR')
vitorias = 0

while True:
    numeroComputador = randint(0, 10)
    numeroUsuario = int(input('Digite um valor: '))
    escolha = ' '
    while escolha not in 'PI':
        escolha = input('Par ou Ímpar? [P/I]: ').strip().upper()[0]
    soma = numeroComputador + numeroUsuario
    if soma % 2 == 0:
        resultado = 'P'
        texto = 'DEU PAR'
    else:
        resultado = 'I'
        texto = 'DEU ÍMPAR'
    print(f'Você jogou {numeroUsuario} e o computador {numeroComputador}. Total de {soma} {texto}')
    if escolha != resultado:
        print('VOCÊ PERDEU!')
        break
    else:
        print('''VOCÊ VENCEU! 
Vamos jogar novamente...''')
        vitorias += 1

print(f'GAME OVER! Você venceu {vitorias} vezes')