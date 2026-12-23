#DESAFIO 11 - Faça um programa que leia a largura e a altura de uma parede em metros, calcule sua área e a
# quantidade de tintas necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2m²

l = float(input('Digite a largura da parede: '))
a = float(input('Digite a altura da parede: '))
ar = l * a
tinta = ar / 2
print('Você tem uma área de {}m². Para pintá-la você irá precisar de {} litros de tintas'.format(ar, tinta))

