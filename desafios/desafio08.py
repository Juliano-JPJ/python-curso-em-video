# DESAFIO 08 - Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros
# DESAFIO BONUS: Exiba também os quilômetros, hectômetros, decâmetros e decímetros

m = float(input('Digite os metros que deseja calcular: '))
km = m / 1000
hm = m / 100
dam = m / 10
dm = m * 10
cm = m * 100
mm = m * 1000

print('{}m possuí {:.0f}cm e {:.0f}mm'.format(m, cm, mm))
print('{}m correspondem à {}km, {}hm, {}dam e {:.0f}dm'.format(m, km, hm, dam, dm))
