# Crie um algoritmo que leia um número inteiro. Se o número lido for positivo,
# escreva uma mensagem indicando se ele é par ou ímpar.

while True:
    numero_input = input("Digite um número: ") # A variável numero recebe um
    # número inteiro digitado pelo usuário.
    try:
        numero = int(numero_input)
        print(f"Número aceito com sucesso!")
        break
    except ValueError:
        print("Digite um número sem ponto ou vírgula!")
              
if numero % 2 == 0: # Se a variável numero for divisível por 2 e sempre sobrar
    # zero.
    print(f"O número {numero} é par!") # Imprima na tela "O número é par!".
else: # Senão.
    print(f"O número {numero} é impar!") # Imprima na tela "O número é impar!"
