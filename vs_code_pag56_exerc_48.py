# Faça um algoritmo que receba três números e mostre quando o número estiver na situação de maior número
# digitado.

numero_1 = float(input("Digite o primeiro número: "))
numero_2 = float(input("Digite o segundo número: "))
numero_3 = float(input("Digite o terceiro número: "))

if numero_1 > numero_2 and numero_1 > numero_3:
    print("O primeiro número", "{:.0f}".format(numero_1), ", é maior que o segundo", "{:.0f}".format(numero_2), "e o terceiro", "{:.0f}".format(numero_3),"!")

elif numero_2 > numero_1 and numero_2 > numero_3:
    print("O segundo número", "{:.0f}".format(numero_2), ", é maior que o primeiro", "{:.0f}".format(numero_1), "e o terceiro", "{:.0f}".format(numero_3),"!")

else:
    print("O terceiro número", "{:.0f}".format(numero_3), ", é maior que o primeiro", "{:.0f}".format(numero_1), "e o segundo", "{:.0f}".format(numero_2),"!")
    