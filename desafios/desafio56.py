#DESAFIO 56 - Desenvolva um programa que leia nome, idade e sexo de 4 pessoas. No final do programa, mostre:
# A média de idade do grupo
# Qual é o nome do homem mais velho
# Quantas mulheres têm menos de 20 anos

idades = 0
idadeMaisVelho = 0
quantidadeMulheres = 0
for c in range(0, 4):
    nome = input(('Digite o seu nome: '))
    sexo = input('Digite o seu sexo, sendo: \n'
                 '[F] Feminino \n'
                 '[M] Masculino \n'
                 '').upper()
    idade = int(input('Digite sua idade: '))
    idades += idade
    if sexo == 'F':
        if idade < 20:
            quantidadeMulheres += 1
    elif sexo == 'M':
        if idade > idadeMaisVelho:
            nomeMaisVelho = nome
            idadeMaisVelho = idade

mediaIdades = idades / 4

print('''A médias das idades é {:.2f} 
Existem {} mulheres com menos de 20 anos 
O nome do homem mais velho é {}'''.format(mediaIdades, quantidadeMulheres, nomeMaisVelho))
