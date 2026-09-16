# Escreva um algoritmo que receba um número e mostre o número, se ele estiver entre quinze (inclusive) e
# quarenta.

numero = float(input("Digite um número: "))

if numero >= 15 and numero <= 40:
    print("O número digitado", "{:.0f}".format(numero), "está entre 15 e 40!")
else:
    print("O número digitado, não está entre 15 e 40!")
