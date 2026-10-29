# Crie um algoritmo que leia um número inteiro. Se o número lido for positivo, escreva uma mensagem
# indicando se ele é par ou ímpar.

while True:
    numero_input = int(input("Digite um número: "))
    # A variável numero recebe um número inteiro digitado pelo usuário.
    try: # Se o usuário digitar letras, pontos ou vírgulas o python gera um código
        # de erro.
        numero = int(numero_input) # A variável numero recebe a variável
        # numero_input convertida para um número inteiro.
        print(f"Número aceito com sucesso!") # Imprima na tela "Número aceito com
        # sucesso!"
        break # Sai do Loop!
    except ValueError: # Se gerar um código de erro...
        print("Digite um número sem ponto ou vírgula!") #Imprima na tela "Digite um
        #número sem ponto ou vírgula!"
        
if numero % 2 == 0: # Se a variável numero for divisível por 2 e sempre sobrar
    # zero.
    print("O número", "{}".format(numero), "é par!") # Imprima na tela "O número é par!".
else: # Senão.
    print("O número", "{}".format(numero), "é impar!") # Imprima na tela "O número é impar!"
