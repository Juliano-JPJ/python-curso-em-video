#DESAFIO 12 - Faça um algoritmo que leia o preço de um produto e mostre seu novo preço com 5% de desconto

preco = float(input('Digite o valor do produto: R$'))
precoComDesconto = preco - (preco * 0.05)

print('O preço com desconto é R${:.2f}'.format(precoComDesconto))
