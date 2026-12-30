#DESAFIO 55 - Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior eo menor
# peso lidos


for c in range(1, 6):
    peso = float(input('Digite o peso da {}ª pessoa: '.format(c)))
    if c == 1:
        maior = peso
        menor = peso
    if peso > maior:
        maior = peso
    elif peso < menor:
        menor = peso

print('O maior peso é {:.1f}Kg e o menor peso é {:.1f}Kg'.format(maior, menor))