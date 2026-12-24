#DESAFIO 20 - O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos.
# Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

import random

aluno1 = input('Digite o primeiro nome: ')
aluno2 = input('Digite o segundo nome: ')
aluno3 = input('Digite o terceiro nome: ')
aluno4 = input('Digite o quarto nome: ')
alunos = [aluno1, aluno2, aluno3, aluno4]

random.shuffle(alunos)

print('A ordem de apresentação será:\n{}'.format(alunos))