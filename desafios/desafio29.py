#DESAFIO 29 - Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80km/h, mostre uma mensagem
# dizendo que ele foi multado. A multa vai custar R$7,00 por cada Km acima do limite

velocidade = float(input('Digite a velocidade do carro em km/h: '))
if velocidade > 80:
    multa = (velocidade - 80) * 7
    print('Você ultrapassou a velocidade limite de 80km/h. Você foi multado em R${:.2f}'.format(multa))
else:
    print('Boa viagem!')


