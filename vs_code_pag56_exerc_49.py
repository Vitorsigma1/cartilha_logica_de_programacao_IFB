# Escreva um algoritmo que receba dois núemros e informe a diferença do maior pelo menor.

numero_1 = float(input("Digite um número: "))
numero_2 = float(input("Digite outro número: "))

if numero_1 > numero_2:
    diferenca = numero_1 - numero_2
    print("A diferença entre os dois números é: ", "{:.0f}".format(diferenca))

elif numero_2 > numero_1:
    diferenca = numero_2 - numero_1
    print("A diferença entre os dois números é: ", "{:.0f}".format(diferenca))

else:
    print("Os números que você digitou são iguais!")
