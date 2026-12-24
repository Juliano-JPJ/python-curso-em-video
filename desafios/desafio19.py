#DESAFIO 19 - Um professor quer sortear um dos seus quatro alunos para apagar o quadro.
# Faça um programa que ajuda ele, lendo o nome deles e escrevendo o nome do escolhido

import random

aluno1 = input('Digite o primeiro nome: ')
aluno2 = input('Digite o segundo nome: ')
aluno3 = input('Digite o terceiro nome: ')
aluno4 = input('Digite o quarto nome: ')
lista = [aluno1, aluno2, aluno3, aluno4]

escolhido = random.choice(lista)
print('O aluno escolhido foi {}'.format(escolhido))
