#DESAFIO 31 - Desenvolva um programa que pergunte a distância de uma viagem em Km. Calcule o preço da passagem,
# cobrando R$0.50 por Km para viagens de até 200Km e R$0.45 para viagens mais longas

distanciaViagem = float(input('Digite a distância da viagem em Km: '))
if distanciaViagem <= 200:
    valorViagem = distanciaViagem * 0.5
else:
    valorViagem = distanciaViagem * 0.45
print('O valor à pagar é R${:.2f}. Boa viagem'.format(valorViagem))