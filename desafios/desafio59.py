#DESAFIO 59 - Crie um programa que leia dois valores e mostre um menu na tela:
# [1] Somar
# [2] Multiplicar
# [3] Maior
# [4] Novos números
# [5] Sair do programa
# Seu programa deverá realizar a operação solicitada em cada caso

n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
resposta = 0

while resposta != 5:
    resposta = int(input('[1] Somar \n'
          '[2] Multiplicar \n'
          '[3] Maior \n'
          '[4] Novos números \n'
          '[5] Sair do programa \n'
          ''))
    if resposta == 1:
        print('A soma dos valores é {}'.format(n1 + n2))
    elif resposta == 2:
        print('A multiplicação dos valores é {}'.format(n1 * n2))
    elif resposta == 3:
        if n1 > n2:
            print('O maior número é {}'.format(n1))
        elif n2 > n1:
            print('O maior número é {}'.format(n2))
        else:
            print('Os dois valores são iguais')
    elif resposta == 4:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
    elif resposta < 1 or resposta > 5:
        print('Digite um valor válido')
print('Obrigado por usar o programa')