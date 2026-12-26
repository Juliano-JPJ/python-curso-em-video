#DESAFIO 23 - Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos digitos separados
# Ex: 1834
# unidade: 4
# dezena: 3
# centena: 8
# milhar: 1

n = input('Digite um número entre 0 a 9999: ')
n = n.zfill(4)
print('Unidade: {}'.format(n[3]))
print('Dezena: {}'.format(n[2]))
print('Centena: {}'.format(n[1]))
print('Milhar: {}'.format(n[0]))
