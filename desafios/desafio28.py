#DESAFIO 28 - Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5 e peça para o
# usuário tentar descobrir qual foi o número escolhido pelo computador. O programa deverá escrever na tela se o
# usuário venceu ou perdeu

from random import randint
from time import sleep

numeroComputador = randint(0, 5)
numeroUsuario = int(input('Digite um número de 0 a 5: '))
print('PROCESSANDO...')
sleep(2)
print('O número escolhido pelo computador foi {}'.format(numeroComputador))
if numeroUsuario == numeroComputador:
    print('Parabéns, você acertou')
else:
    print('Mais sorte na próxima tentativa')
