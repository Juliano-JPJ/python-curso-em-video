#DESAFIO 37 - Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual
# será a base de conversão:
# 1 para binário
# 2 para octal
# 3 para hexadecimal

numero = int(input('Digite um número inteiro: '))
escolha = int(input('Escolha uma base de conversão, digite 1 para BINÁRIO, 2 para OCTAL ou 3 para HEXADECIMAL: '))
if escolha == 1:
    conversao = 'binária'
    resultado = bin(numero)[2:]
elif escolha == 2:
    conversao = 'octal'
    resultado = oct(numero)[2:]
elif escolha == 3:
    conversao = 'hexadecimal'
    resultado = hex(numero)[2:]
else:
    conversao = ''
    resultado = ''

if 1 <= escolha <= 3:
    print('A conversão {} de {} é {}'.format(conversao, numero, resultado))
else:
    print('ERRO! Digite um número válido')
