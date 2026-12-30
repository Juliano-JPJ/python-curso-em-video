#DESAFIO 53 - Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando
# os espaços

frase = str(input('Digite uma frase: ')).strip().upper()
frase = frase.replace(' ', '')
fraseAoContrario = ''

for letra in range(len(frase) - 1, -1, -1):
    fraseAoContrario += frase[letra]
if frase == fraseAoContrario:
    print('A frase é um palíndromo')
else:
    print('A frase não é um palíndromo')

