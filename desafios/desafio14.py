#DESAFIO 14 - Escreva um programa que converta uma temperatura digitada em celsius para fahrenheit

celcius = float(input('Digite a temperatura em ºC: '))
fahrenheit = (celcius * 1.8) + 32
print('A temperatura de {}ºC corresponde a {}ºF'.format(celcius, fahrenheit))
