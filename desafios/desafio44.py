#DESAFIO 44 - Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço
# normal e condição de pagamento:
# à vista dinheiro/cheque: 10% de desconto
# à vista no cartão: 5% de desconto
# em até 2x no cartão: preço normal
# 3x ou mais no cartão: 20% de juros

precoProduto = float(input('Digite o preço do produto: R$'))
condicao = int(input('Escolha a condição de pagamento, sendo: \n'
                     '[1] À vista no dinheiro/cheque \n'
                     '[2] À vista no cartão \n'
                     '[3] Em até 2 vezes no cartão \n'
                     '[4] 3 vezes ou mais no cartão\n'
                     ''))
if precoProduto <= 0:
    print('ERRO! Digite um valor válido para o produto')
else:
    if condicao < 1 or condicao > 4:
        print('ERRO! Digite uma condição válida')
    else:
        if condicao == 1:
            precoProduto -= precoProduto * 0.1
        elif condicao == 2:
            precoProduto -= precoProduto * 0.05
        elif condicao == 4:
            precoProduto += precoProduto * 0.2
        print('O preço do produto será R${:.2f}'.format(precoProduto))
