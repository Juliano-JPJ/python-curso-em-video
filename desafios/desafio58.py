#DESAFIO 58 - Melhore o jogo do desafio 28, onde o computador vai "pensar" em um número entre 0 e 10. Só que agora
# o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites forem necessários para vencer

from random import randint

numeroComputador = randint(0, 10)
numeroUsuario = int(input('Digite um número de 0 a 10: '))
tentativas = 1

while numeroUsuario != numeroComputador:
    if numeroUsuario < numeroComputador:
        print('O número que estou pensando é maior! Tente novamente')
    else:
        print('O número que estou pensando é menor! Tente novamente')
    numeroUsuario = int(input('Digite um número de 0 a 10: '))
    tentativas += 1

print('Parábens, você acertou! O número era {} e você precisou de {} tentativas'.format(numeroComputador, tentativas))
