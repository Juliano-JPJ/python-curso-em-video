#DESAFIO 18 - Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e
# tangente desse ângulo

import math

angulo = float(input('Digite um ângulo: '))
anguloRad = math.radians(angulo)
seno = math.sin(anguloRad)
cosseno = math.cos(anguloRad)
tangente = math.tan(anguloRad)

print('O ângulo {} possui seno {:.2f}, cosseno {:.2f} e tangente {:.2f}'.format(angulo, seno, cosseno, tangente))