# Crie um algoritmo que receba dois pesos e mostre quando o primeiro peso for maior que o segundo.

peso_1 = float(input("Digite um valor em kg para o primeiro peso: ").replace(",", "."))
# A variável peso_1 recebe um número Real e aceita decimais com ponto ou virgula
peso_2 = float(input("Digite um valor em kg para o segundo peso: ").replace(",", "."))
# A variável peso_2 recebe um número Real e aceita decimais com ponto e vírgula

if peso_1 > peso_2: # Se a variável peso_1 for maior que a variável peso_2
    print("O valor do primeiro peso:", "{}".format(peso_1),"kg", "é maior que o valor do segundo peso:", "{}".format(peso_2),"kg!")
    # Imprima na tela O valor do primeiro peso é maior que o valor do segundo peso!
else: # Senão
    print("O valor do primeiro peso não é maior que o do segundo peso!")
    # Imprima na tela O valor do primeiro peso não é maior que o do segundo peso!
    print("Tente novamente!")
    # Imprima na tela Tente novamente!
