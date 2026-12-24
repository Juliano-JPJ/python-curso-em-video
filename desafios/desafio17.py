#DESAFIO 17 - Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo,
# calcule e mostre o comprimento da hipotenusa

import math

catetoOposto = float(input('Digite o cateto oposto: '))
catetoAdjacente = float(input('Digite o cateto adjacente: '))
hipotenusa = math.hypot(catetoOposto, catetoAdjacente)
print('Um triângulo retângulo com cateto oposto {} e cateto adjacente {}, possui o comprimento da hipotenusa sendo {:.2f}'.format(catetoOposto, catetoAdjacente, hipotenusa))
