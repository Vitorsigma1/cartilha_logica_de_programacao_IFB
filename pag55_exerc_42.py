# Construa um algoritmo que receba um número e mostre se o número recebido é
# impar.

numero = int(input("Digite um número: "))

if numero % 2 != 0:
    print(f"O número {numero:.0f}, é impar!")
else:
    print(f"Digite novamente esse número é par!")
