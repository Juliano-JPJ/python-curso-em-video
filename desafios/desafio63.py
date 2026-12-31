#DESAFIO 63 - Escreva um programa que leia um número n inteiro qualquer e mostre na tela os n primeiros elementos
# de uma Sequência de Fibonacci
# Ex: 0 -> 1 -> 1 -> 2 -> 3 -> 5 -> 8

n = int(input('Digite quantos elementos você deseja ver: '))
cont = 1
n1 = 0
n2 = 1
while cont <= n:
    print(n1, end=' ')
    proximo = n1 + n2
    n1 = n2
    n2 = proximo
    cont += 1