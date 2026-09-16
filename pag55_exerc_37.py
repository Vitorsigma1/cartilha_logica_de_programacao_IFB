# Construa um algoritmo que receba um número e mostre o número somente se ele
# estiver entre trinta e duzentos e oitenta e um (inclusive).

numero = int(input("Digite um número: "))

if numero >=30 and numero <= 281:
    print(f"O número digitado foi: ", (numero))
else:
    print(f"O número digitado não está entre 30 e 281!")
