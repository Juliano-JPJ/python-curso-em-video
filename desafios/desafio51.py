#DESAFIO 51 - Desenvolva um programa que leia o primeiro termo e a razão de uma Progressão Aritmético.
# No final, mostre os 10 primeiros termos dessa progressão

n = int(input('Digite um número: '))
razao = int(input('Digite a razão: '))
for c in range(1, 11):
    print(n)
    n += razao

