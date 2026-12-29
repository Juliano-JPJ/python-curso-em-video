#DESAFIO 36 - Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa. O programa
# vai perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar
# Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário
# ou então o empréstimo será negado

valorCasa = float(input('Digite o valor da casa: R$'))
salario = float(input('Digite o seu salário: R$'))
anosParaPagar = int(input('Digite em quantos anos você irá pagar: '))

if valorCasa <= 0 or anosParaPagar <= 0 or salario <= 0:
    print('ERRO! Nenhum dos valores poderá ser preenchido com 0 ou números negativos')
else:
    parcelas = anosParaPagar * 12
    valorParcelas = valorCasa / parcelas
    if valorParcelas > salario * 0.3:
        print('Empréstimo negado, o valor das parcelas excede 30% do seu salário')
    else:
        print('Empréstimo aprovado! Parcelas: {} vezes de R${:.2f}'.format(parcelas, valorParcelas))