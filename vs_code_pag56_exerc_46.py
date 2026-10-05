# Construa um algoritmo que receba dois números e mostre quando o primeiro for maior e quando for menor
# que o segundo.

numero_1 = float(input("Digite um número: "))
numero_2 = float(input("Digite outro número: "))

if numero_1 > numero_2:
    print("O primeiro número é", "{:.0f}".format(numero_1), ", é maior que o segundo número", "{:.0f}".format(numero_2),"!")

elif numero_1 == numero_2:
    print("O primeiro número é", "{:.0f}".format(numero_1), ", é igual ao segundo número", "{:.0f}".format(numero_2),"!")
    
