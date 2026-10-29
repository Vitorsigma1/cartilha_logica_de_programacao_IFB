# Elabore um algoritmo que receba dois números e mostre quando o primeiro for maior, quando for menor e
# quando for igual ao segundo.

numero_1_input = input("Digite um número: ").replace(",", ".")
# A variável numero_1 recebe um número decimal digitado pelo usuário.
numero_1 = float(numero_1_input)
# A variável numero_1 recebe a variável numero_1_input convertida para números
# decimais.
numero_2_input = input("Digite um outro número: ").replace(",", ".")
# A variável numero_2 recebe um outro número decimal digitado pelo usuário.
numero_2 = float(numero_2_input)
# A variável numero_2 recebe a variável numero_1_input convertida para números
# decimais.

if numero_1 > numero_2:
    print("O primeiro número é", "{:.0f}".format(numero_1), ", é maior que o segundo número", "{:.0f}".format(numero_2),"!")
    
elif numero_1 == numero_2: # Se a variável numero_1 for maior que a variável numero_2.
    print("O primeiro número é", "{:.0f}".format(numero_1), ", é igual ao segundo número", "{:.0f}".format(numero_2),"!")
    # Imprima na tela "O primeiro número (numero_1) é maior que o segundo número
    # (numero_2).
else: # Senão.
    print("O primeiro número é", "{:.0f}".format(numero_1), ", é menor que o segundo número", "{:.0f}".format(numero_2),"!")
    # Imprima na tela "O primeiro número (numero_1) é menor que o segundo número
    # (numero_2).
