#DESAFIO 70 - Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário
# vai continuar. No final mostre:
# Qual o total gasto na compra
# Quantos produtos custam mais de R$1000
# Qual é o nome do produto mais barato

totalGasto = 0
maisDeMil = 0
precoMaisBarato = 0

while True:
    nomeProduto = input('Nome do produto: ')
    preco = float(input('Preço: R$'))

    if precoMaisBarato == 0:
        precoMaisBarato = preco
        produtoMaisBarato = nomeProduto
    elif preco < precoMaisBarato:
        precoMaisBarato = preco
        produtoMaisBarato = nomeProduto

    if preco > 1000:
        maisDeMil += 1

    totalGasto += preco

    while True:
        resposta = input('Quer continuar? [S/N]: ').strip().upper()[0]
        if resposta in 'SN':
            break
    if resposta == 'N':
        break

print(f'''FIM DO PROGRAMA
O total da compra foi R${totalGasto:.2f}
Temos {maisDeMil} produtos custando mais de R$1000.00
O produto mais barato foi {produtoMaisBarato} que custa R${precoMaisBarato:.2f}''')