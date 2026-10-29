# Escreva um algoritmo que receba dois núemros e informe a diferença do maior pelo menor.

numero_1_input = input("Digite um número: ").replace(",", ".") # A variável
# numero_1_input recebe um número digitado pelo usuário.
numero_1 = float(numero_1_input) # A variável numero_1 recebe a variável
# numero_1_input convertida para número decimal.

numero_2_input = input("Digite outro número: ").replace(",", ".") # A variável
# numero_2_input recebe um número digitado pelo usuário.
numero_2 = float(numero_2_input) # A variável numero_2 recebe a variável
# numero_2_input convertida para número decimal.

if numero_1 > numero_2: # Se a variável numero_1 for maior que a variável
# numero_2.
    diferenca = numero_1 - numero_2 # A variável diferenca recebe a variável
    # numero_1 menos a variável numero_2.
    print("A diferença entre os dois números é: ", "{:.0f}".format(diferenca))
    # Imprima na tela "A diferença entre os dois números é...
elif numero_2 > numero_1: # Então se a variável numero_2 for maior que a
    # variável numero_1.
    diferenca = numero_2 - numero_1 # A variável diferenca recebe a variável
    # numero_2 menos a variável numero_1.
    print("A diferença entre os dois números é: ", "{:.0f}".format(diferenca))
    # Imprima na tela "A diferença entre os dois números é: (diferenca).
else: # Senão.
    print("Os números que você digitou são iguais!") 
    # Imprima na tela "Os números que você digitou são iguais!"
    