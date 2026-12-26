#DESAFIO 22 - Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiúsculas
# O nome com todas as letras minúsculas
# Quantas letras tem ao todos sem considerar espaços
# Quantas letras tem o primeiro nome

nome = str(input('Digite o seu nome completo: ')).strip()
print('Seu nome em maiúsculas é {}'.format(nome.upper()))
print('Seu nome em minúsculas é {}'.format(nome.lower()))
print('Seu nome ao todos tem {} letras'.format(len(nome.replace(' ', ''))))
primeiroNome = nome.split()
print('Seu primeiro nome é {} e ele possuí {} letras'.format(primeiroNome[0], len(primeiroNome[0])))