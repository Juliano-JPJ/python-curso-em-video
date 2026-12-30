#DESAFIO 52 - Faça um programa que leia um número inteiro e diga se ele é ou não um número primo

divisores = 0
n = int(input('Digite um número: '))
for c in range(1, n + 1):
    if n % c == 0:
        divisores += 1
if divisores == 2:
    print('O número {} é primo'.format(n))
else:
    print('O número {} não é primo'.format(n))

