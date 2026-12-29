# Escreva um algoritmo que receba o nome e o sexo de uma pessoa. Informar o nome
# quando masculino e quando feminino.


nome_pessoa = input("Digite seu nome: ").strip()
# A variável nome_pessoa recebe 'O nome da pessoa' e o método .strip() remove os
# espaços em branco.

while True:    
    sexo = input("Digite masculino ou feminino? ").strip().lower()
    # A variável sexo recebe 'masculino' ou 'feminino' e o método .strip() remove os
    # espaços em branco, o método .lower() converte tudo para letras minúsculas.

    if sexo == "masculino" or sexo == "feminino":
    # Se a variável 'sexo' for igual a "masculino ou "feminino"
        print(f"O seu nome é {nome_pessoa}!")
        # Imprima na tela O seu nome é 'nome da pessoa'
        break # Sai do 'Loop'!
    else: # Senão
        print("Erro! Digite ou masculino ou feminino!")
        # Imprima na tela Erro! Digite ou masculino ou feminino!


