#DESAFIO 62- Melhore o desafio 61, perguntando para o usuário se ele quer mostrar mais alguns termos. O programa
# encerra quando ele disser que quer mostrar 0 termos

n = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão da PA: '))
termo = n
cont = 1
while cont <= 10:
    print(termo, end=' ')
    termo += razao
    cont += 1
termos = 1
while termos != 0:
    termos = int(input('\nQuantos termos você quer mostrar agora? '))
    cont = 1
    while cont <= termos:
        print(termo, end=' ')
        termo += razao
        cont += 1
print('Programa encerrado!')

