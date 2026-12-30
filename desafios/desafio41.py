#DESAFIO 41: A Confederação nacional de Natação precisa de um programa que leia o ano de nascimento de um
# atleta e mostre sua categoria, de acordo com a idade:
# Até 9 anos: Mirim
# Até 14 anos: Infantil
# Até 19 anos: Junior
# Até 25 anos: Sênior
# Acima: Master

from datetime import date

anoNascimento = int(input('Digite seu ano de nascimento: '))
anoAtual = date.today().year
idade = anoAtual - anoNascimento

if anoNascimento <= 0 or anoNascimento > anoAtual:
    print('ERRO! Digite um ano válido')
else:
    print('O atleta tem {} anos'.format(idade))
    if idade <= 9:
        print('Categoria Mirim')
    elif idade <= 14:
        print('Categoria Infantil')
    elif idade <= 19:
        print('Categoria Junior')
    elif idade <= 25:
        print('Categoria Sênior')
    else:
        print('Categoria Master')