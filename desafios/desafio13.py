#DESAFIO 13 - Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento

salario = float(input('Digite o salário do funcionário: R$'))
novoSalario = salario + (salario * 0.15)

print('O novo salário do funcionário é R${:.2f}'.format(novoSalario))