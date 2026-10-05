# Faça um algoritmo que receba três números e mostre quando o número estiver na
# situação de maior número digitado.

numero_1 = float(input("Digite o primeiro número: "))
numero_2 = float(input("Digite o segundo número: "))
numero_3 = float(input("Digite o terceiro número: "))

if numero_1 > numero_2 and numero_1 > numero_3:
    print(f"O primeiro número {numero_1:.0f} é maior que o segundo {numero_2:.0f} e o terceiro {numero_3:.0f}!")

elif numero_2 > numero_1 and numero_2 > numero_3:
    print(f"O segundo número {numero_2:.0f} é maior que o primeiro {numero_1:.0f} e o terceiro {numero_3:.0f}!")

else:
    print(f"O terceiro número {numero_3:.0f} é maior que o segundo {numero_2:.0f} e o primeiro {numero_1:.0f}!")
    
