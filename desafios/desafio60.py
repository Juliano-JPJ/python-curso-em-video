#DESAFIO 60 - Faça um programa que leia um número qualquer e mostre o seu fatorial
# Ex 5! = 5 x 4 x 3 x 2 x 1 = 120



n = int(input('Digite um número: '))
fatorial = 1

print('{}! ='.format(n), end='')
while n != 0:
    if n != 1:
        print(' {} x'.format(n), end='')

    else:
        print(' {} = '.format(n), end='')
    fatorial *= n
    n -= 1
print(fatorial)