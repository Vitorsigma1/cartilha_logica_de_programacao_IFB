# Construa um algoritmo que receba dois números e mostre quando o primeiro for maior e quando for menor
# que o segundo.

numero_1_input = float(input("Digite um número: ")) # A variável numero_1 recebe um número decimal".
numero_1 = float(numero_1_input) # A variável numero_1 recebe a variável
#numero_1_input convertida para um número decimal.

numero_2_input = float(input("Digite outro número: ")) 
# A variável numero_2 recebe um outro número decimal".
numero_2 = float(numero_2_input) # A variável numero_2 recebe a vatiável
# numero_2_input convertida para um número decimal.

if numero_1 > numero_2: # Se a variável numero_1 for maior que a variável
    # numero_2".
    print("O primeiro número é", "{:.0f}".format(numero_1), ", é maior que o segundo número", "{:.0f}".format(numero_2),"!")
    # Imprimir na tela "O primeiro número (numero_1) é maior que o segundo
    # número (numero_2)."
elif numero_1 == numero_2: # Senão a variável numero_1 for igual a variável
    # numero_2. 
    print("O primeiro número é", "{:.0f}".format(numero_1), ", é igual ao segundo número", "{:.0f}".format(numero_2),"!")
    #Imprima na tela "O primeiro número (numero_1) é igual ao segundo número
    # (numero_2)."
