# DESAFIO 08 - Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros

m = int(input('Digite os metros que deseja calcular: '))
cm = m * 100
mm = m * 1000

print('{}m possuí {}cm e {}mm'.format(m, cm, mm))