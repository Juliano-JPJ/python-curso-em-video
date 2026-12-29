#DESAFIO 42 - Refaça o DESAFIO 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo
# será formado:
# EQUILÁTERO: Todos os lados iguais
# ISÓSCELES: Dois lados iguais
# ESCALENO: Todos os lados diferentes

r1 = float(input('Digite o comprimento da primeira reta: '))
r2 = float(input('Digite o comprimento da segunda reta: '))
r3 = float(input('Digite o comprimento da terceira reta: '))

if (r1 + r2) > r3 and (r1 + r3) > r2 and (r2 + r3) > r1:
    print('É possível formar um triângulo')
    if r1 == r2 and r2 == r3:
        print('O triângulo será EQUILÁTERO')
    elif r1 == r2 or r1 == r3 or r2 == r3:
        print('O triângulo será ISÓSCELES')
    else:
        print('O triângulo será ESCALENO')
else:
    print('Não é possível formar um triângulo')