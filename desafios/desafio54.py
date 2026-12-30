#DESAFIO 54 - Crie um programa que leia o ano de nascimento de sete pessoas. No final, mostre quantas
# pessoa ainda não atingiram a maioridade e quantas já são maiores

from datetime import date
anoAtual = date.today().year
maioresDeIdade = 0
menoresDeIdade = 0
for c in range(1, 8):
    anoNascimento = int(input('Digite ano de nascimento da {}ª pessoa: '.format(c)))
    idade = anoAtual - anoNascimento
    if idade >= 18:
        maioresDeIdade += 1
    else:
        menoresDeIdade += 1
print('Ao todo existem {} pessoas maiores de idade e {} menores de idade'.format(maioresDeIdade, menoresDeIdade))
