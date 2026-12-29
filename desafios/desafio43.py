#DESAFIO 43 - Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu
# status, de acordo com a tabela abaixo:
# Abaixo de 18.5: Abaixo do Peso
# Entre 18.5 e 25: Peso ideal
# 25 até 30: Sobrepeso
# 30 até 40: Obesidade
# Acima de 40: Obesidade mórbida

peso = float(input('Digite seu peso em Kg: '))
altura = float(input('Digite sua altura: '))
if peso <= 0 or altura <= 0:
    print('ERRO! Digite valores válidos')
else:
    imc = peso / (altura ** 2)
    print('Seu IMC é {:.2f}'.format(imc))
    if imc < 18.5:
        print('Status: Abaixo do Peso')
    elif imc < 25:
        print('Status: Peso ideal')
    elif imc < 30:
        print('Status: Sobrepeso')
    elif imc < 40:
        print('Status: Obesidade')
    else:
        print('Status: Obesidade mórbida')