#DESAFIO 64 - Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando
# o usuário digitar 999, que é a condição de parada. No final, mostre quantos números foram digitados e qual foi
# a soma entre eles (desconsiderando o flag)

n = 0
soma = 0
cont = 0
while n != 999:
    n = int(input('Digite um número inteiro (digite 999 para sair do programa): '))
    if n != 999:
        soma += n
        cont += 1
print('A soma dos {} números digitados é {}'.format(cont, soma))
