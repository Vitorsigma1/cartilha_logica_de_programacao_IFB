# Escreva um algoritmo que receba dois números e informe a diferença do maior
# pelo menor.

numero_1 = float(input("Digite um número: "))
numero_2 = float(input("Digite outro número: "))

if numero_1 > numero_2:
    diferenca = numero_1 - numero_2
    print(f"A difereça entre os dois números é: {diferenca:.0f}")

elif numero_2 > numero_1:
    diferenca = numero_2 - numero_1
    print(f"A diferença entre os dois números é: {diferenca:.0f}")

else:
    print("Os números que você digitou são iguais!")
    
