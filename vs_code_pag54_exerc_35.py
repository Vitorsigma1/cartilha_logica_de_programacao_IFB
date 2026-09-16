# Faça um algoritmo que receba um número e mostre o número somente quando o número for par.

numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print("O número digitado", "{:.0f}".format(numero), "é par!")
else:
    print("O número digitado", "{:.0f}".format(numero), "é ímpar!")
