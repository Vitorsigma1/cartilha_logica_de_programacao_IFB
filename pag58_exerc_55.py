 # Faça um algoritmo que receba um número e informe quando ele for maior e menor
# que o número 100.

numero = float(input("Digite um número: ").replace(",", "."))
# A variável numero recebe e aceita um número Real decimal por causa do
# .replace(",", ".")

if numero > 100: # Se a variável numero for maior que 100
    print("O número digitado é maior que 100!")
    # Imprima na tela O número digitado é maior que 100!
else: # Senão
    print("O número digitado é menor que 100!")
    # Imprima na tela O número digitado é menor que 100!
