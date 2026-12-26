#DESAFIO 26 - Faça um programa que leia uma frase pelo teclado e mostre:
# Quantas vezes parece a letra 'A'
# Em que posição ela aparece a primeira vez
# Em que posição ela aparece a última vez

frase = str(input('Digite qualquer frase: ')).upper().strip()
print(frase.count('A'))
print(frase.find('A') + 1)
print(frase.rfind('A') + 1)
