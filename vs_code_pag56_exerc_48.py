# Faça um algoritmo que receba três números e mostre quando o número estiver na situação de maior número
# digitado.

numero_1_input = input("Digite o primeiro número: ").replace(",", ".")
# A variável numero_1 recebe um número decimal digitado pelo usuário".
numero_1 = float(numero_1_input) # A variável numero_1 recebe a variável
# numero_1_input convertida em um número decimal.

numero_2_input = input("Digite o segundo número: ").replace(",", ".")
# A variável numero_2 recebe um número decimal digitado pelo usuário".
numero_2 = float(numero_2_input) # A variável numero_2 recebe a variável
# numero_2_input convertida em um número decimal.

numero_3_input = input("Digite o terceiro número: ").replace(",", ".")
# A variável numero_3 recebe um número decimal digitado pelo usuário".
numero_3 = float(numero_3_input) # A variável numero_2 recebe a variável
# numero_3_input convertida em um número decimal.

if numero_1 > numero_2 and numero_1 > numero_3:
# Se a variável numero_1 for maior que a variável numero_2 e a variável numero_1
# também for maior que a variável numero_3.
    print("O primeiro número", "{:.0f}".format(numero_1), ", é maior que o segundo", "{:.0f}".format(numero_2), "e o terceiro", "{:.0f}".format(numero_3),"!")
    # Imprima na tela "O primeiro número (numero_1) é maior que o segundo (numero_2)
    # e o terceiro (numero_3).
elif numero_2 > numero_1 and numero_2 > numero_3: # Então se a variável numero_2
# for maior qua a variável numero_1 e a variável numero_2 também for maior que a
# variável numero_3.
    print("O segundo número", "{:.0f}".format(numero_2), ", é maior que o primeiro", "{:.0f}".format(numero_1), "e o terceiro", "{:.0f}".format(numero_3),"!")
    # Imprima na tela "O segundo número (numero_2) é maior que o primeiro
    # (numero_1) e o terceiro (numero_3).
else: # Senão.
    print("O terceiro número", "{:.0f}".format(numero_3), ", é maior que o primeiro", "{:.0f}".format(numero_1), "e o segundo", "{:.0f}".format(numero_2),"!")
    # Imprima na tela "O terceiro número (numero_3) é maior que o segundo
    # (numero_2) e o primeiro (numero_1).
    