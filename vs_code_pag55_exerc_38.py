# Faça um algoritmo que receba nome, idade e altura, exiba somente o nome da pessoa com 1,70m de altura 
# e idade acima de 17 anos.

nome = str(input("Digite seu nome: "))
idade = int(input("Digite sua idade: "))
altura = float(input("Digite a sua altura: "))

if altura == 1.70 and idade >= 17:
    print("O nome digitado foi", "{}".format(nome))
else:
    print("A altura da pessoa é diferente de 1,70m e sua idade é menor que 17 anos!")
    