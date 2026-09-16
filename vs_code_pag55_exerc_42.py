# Construa um algoritmo que receba um número e mostre se o número recebido é impar.

numero = int(input("Digite um número: "))

if numero % 2 != 0:
    print("O número", "{:.0f}".format(numero), "é impar!")
    
else:
    print("Digite novamente, esse número é par!")
