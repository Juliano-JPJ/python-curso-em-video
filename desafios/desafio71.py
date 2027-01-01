#DESAFIO 71 - Crie um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte qual será o valor
# a ser sacado (número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues
#OBS: Considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1

print('=' * 40)
print('BANCO CEV'.center(40))
print('=' * 40)

valor = int(input('Qual valor você deseja sacar? R$'))
cedula = 50
totalCedulas = 0

while True:
    if valor >= cedula:
        valor -= cedula
        totalCedulas += 1
    else:
        if totalCedulas > 0:
            print(f'Total de {totalCedulas} de R${cedula}')
        if cedula == 50:
            cedula = 20
        elif cedula == 20:
            cedula = 10
        elif cedula == 10:
            cedula = 1

        totalCedulas = 0
        if valor == 0:
            break

print('Volte sempre ao BANCO CEV! Tenha um bom dia!')





