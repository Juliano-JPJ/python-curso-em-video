#DESAFIO 60 - Faça um programa que leia um número qualquer e mostre o seu fatorial
# Ex 5! = 5 x 4 x 3 x 2 x 1 = 120



n = int(input('Digite um número: '))
cont = n
fatorial = 1

print('{}! ='.format(n), end='')
while cont != 0:
    if cont != 1:
        print(' {} x'.format(cont), end='')

    else:
        print(' {} = '.format(cont), end='')
    fatorial *= cont
    cont -= 1
print(fatorial)