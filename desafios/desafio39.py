#DESAFIO 39 - Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
# Se ele ainda vai se alistar ao serviço militar
# Se é a hora de se alistar
# Se ja passou do tempó do alistamento
# Seu programa também deverá mostrar o tempo que falta ou que passou do prazo

from datetime import date
anoNascimento = int(input('Digite seu ano de nascimento: '))
anoAtual = date.today().year
if anoNascimento <= 0 or anoNascimento > anoAtual:
    print('ERRO! Digite um ano válido')
else:
    idade = anoAtual - anoNascimento
    if idade < 18:
        print('Você deverá se alistar daqui à {} anos!'.format(18 - idade))
    elif idade == 18:
        print('Parábens, você completou 18 anos, ja está na hora de se alistar')
    else:
        print('Você deveria ter se alistado há {} anos!'.format(idade - 18))
