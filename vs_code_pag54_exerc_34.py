# Crie um algoritmo que receba dois números e mostre a diferença somente quando o primeiro for maior que
# o segundo.

numero_1 = float(input("Digite o primeiro número: "))
numero_2 = float(input("Digite o segundo número: "))

if numero_1 > numero_2:
    diferenca = numero_1 - numero_2
    print("A diferença entre os dois números é: ", "{:.0f}".format(diferenca))
else:
    print("Digite novamente,o primeiro número é menor que o segundo número!")
