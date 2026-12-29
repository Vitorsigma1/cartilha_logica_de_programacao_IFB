# Escreva um algoritmo que receba o nome e o sexo de uma pessoa. Informar o nome quando for masculino e
# quando for feminino.

nome = input("Digite o seu nome: ").strip()
# A variável nome recebe o nome do usuário e o método .strip() remove os espaços em branco

while True: # Enquanto for verdadeiro
    sexo = input("Digite qual é o seu sexo: ").strip().lower()
    # A variável sexo recebe o sexo do usuário, o método .strip() remove os espaços em branco e o
    # método .lower() converte tudo para letras minúsculas

    if sexo == "masculino" or sexo == "feminino":
    # Se a variável sexo for igual a masculino ou a variável sexo for igual a feminino
        print("O seu nome é: " "{}".format(nome))
        # Imprima na tela O seu nome é:
        break # Sai do 'Loop'
    else: # Senão
        print("Erro! Digite masculino ou feminino!")
        # Imprima na tela Erro! Digite masculino ou feminino!

    