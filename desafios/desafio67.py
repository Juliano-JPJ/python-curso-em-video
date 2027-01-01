#DESAFIO 67 - Faça um programa que mostre a tabueada de vários números, um de cada vez, para cada valor digitado pelo
# usuário. O programa será interrompido quando o número solicitado for negativo


while True:
    print('-' * 40)
    valor = int(input('Quer ver a tabuada de qual valor? '))
    print('-' * 40)
    if valor < 0:
        break
    for cont in range (1, 11):
        print(f'{valor} x {cont} = {valor * cont}')
print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')
