#DESAFIO 65 - Crie um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a
# média entre todos os valores e qual foi o maior e o menor valores lidos. O programa deve perguntar ao usuário se
# ele quer ou não continuar a digitar valores

resposta = ''
soma = 0
cont = 0
while resposta != 'N':
    n = int(input('Digite um número: '))
    if cont == 0:
        menor = n
        maior = n
    soma += n
    cont += 1
    if n > maior:
        maior = n
    elif n < menor:
        menor = n
    resposta = str(input('Você quer digitar mais números? [S/N]: ')).upper()
media = soma / cont
print('''Entre os números digitados: 
Maior número: {}
Menor número: {}
Quantidade de números: {}
Média: {:.2f}'''.format(maior, menor, cont, media))
