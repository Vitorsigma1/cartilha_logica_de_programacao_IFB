# Escreva um algoritmo que receba o nome e o sexo de uma pessoa. Informar o nome
# quando masculino e quando feminino.

nome_pessoa = input("Digite seu nome: ")
sexo = input("Digite masculino ou feminino? ")

if sexo == masculino or sexo == feminino:
    print(f"O seu nome é {nome_pessoa}!")
else:
    print("Erro! Digite ou masculino ou feminino!")
