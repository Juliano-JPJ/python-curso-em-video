#DESAFIO 69 - Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa
# deverá perguntar se o usuário quer ou não continuar. No final, mostre:
# Quantas pessoas tem mais de 18 anos
# Quantos homens foram cadastrados
# Quantas muleres tem menos de 20 anos

maioresDeIdade = 0
quantidadeHomens = 0
mulheresMenosDeVinte = 0

while True:
    print('CADASTRE UM PESSOA: ')

    idade = int(input('Idade: '))
    if idade >= 18:
        maioresDeIdade += 1

    while True:
        sexo = input('Sexo [M/F]: ').strip().upper()[0]
        if sexo in 'MF':
            break

    if sexo == 'M':
        quantidadeHomens += 1

    if sexo == 'F' and idade < 20:
        mulheresMenosDeVinte += 1

    while True:
        resposta = input('Quer continuar? [S/N]: ').strip().upper()[0]
        if resposta in 'SN':
            break

    if resposta == 'N':
        break

print(f'''FIM DO PROGRAMA
Total de pessoas com mais de 18 anos: {maioresDeIdade}
Ao todo temos {quantidadeHomens} homens cadastrados
E temos {mulheresMenosDeVinte} mulheres com menos de 20 anos''')