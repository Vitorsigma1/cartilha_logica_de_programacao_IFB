# Crie um algoritmo que leia um número inteiro. Se o número lido for positivo,
# escreva uma mensagem indicando se ele é par ou ímpar.

numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print(f"O número {numero} é par!")
else:
    print(f"O número {numero} é impar!")
