#DESAFIO 34 - Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.
# Para salários superiores a R$1.250.00, calcule um aumento de 10%
# Para inferiores ou iguals, o aumento é de 15%

salario = float(input('Digite seu salário: R$'))
if salario > 1250:
    aumento = salario * 0.1
else:
    aumento = salario * 0.15
salario += aumento
print('Seu aumento foi de R${:.2f}, portanto, seu novo salário será R${:.2f}'.format(aumento, salario))