#Construa um algoritmo que receba um número e mostre o número somente se ele estiver entre trinta e
# duzentos e oitenta e um (inclusive).

numero = float(input("Digite um número: "))

if numero >=30 and numero <= 281:
    print("O numero digitado é", "{:.0f}".format (numero), "e está entre trinta e duzentos e oitenta e um!")
else:
    print("O número digitado não está entre trinta e duzentos e oitenta e um!")
   