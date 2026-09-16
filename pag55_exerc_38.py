# Faça um algoritmo que receba nome, idade e altura, exiba somente o nome da
# pessoa com 1,70m de altura e idade acima de 17 anos.

nome = str(input("Digite o seu nome: "))
idade = int(input("Digite a sua idade: "))
altura = float(input("Digite a sua altuta: "))

if altura == 1.70 and idade >= 17:
    print(f"O nome digitado é ", {nome})
else:
    print(f"A altura da pessoa é diferente de 1,70m e sua idade diferente de 17 anos!")
    
