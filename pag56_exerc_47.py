# Elabore um algoritmo que receba dois números e mostre quando o primeiro for
# maior, quando for menor e quando for igual ao segundo.

numero_1 = float(input("Digite um número: "))
numero_2 = float(input("Digite um outro número: "))

if numero_1 > numero_2:
    print(f"O primeiro número {numero_1:.0f} é maior que o segundo número {numero_2:.0f}!")

elif numero_1 == numero_2:
    print(f"O primeiro número {numero_1:.0f} é igual ao segundo número {numero_2:.0f}!")

else:
    print(f"O primeiro número {numero_1:.0f} é menor que o segundo número {numero_2:.0f}!")
    
    
