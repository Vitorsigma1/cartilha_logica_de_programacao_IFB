# Faça um algoritmo que receba três alturas e informe quando a altura que
# estiver na situação de maior altura.

altura_1 = float(input("Digite o valor da primeira altura em metros: ").replace(",", "."))
# A variável altura_1 recebe um número Real e aceita decimais com ponto ou vírgula
altura_2 = float(input("Digite o valor da segunda altura em metros: ").replace(",", "."))
# A variável altura_2 recebe um número Real e aceita decimais com ponto ou vírgula
altura_3 = float(input("Digite o valor da terceira altura em metros: ").replace(",", "."))
# A variável altura_3 recebe um número Real e aceita decimais com ponto e vírgula

if altura_1 > altura_2 and altura_1 > altura_3:
# Se a variável altura_1 for maior que a variável altura_2 e a variável altura_1 for maior que a variável altura_3
    print(f"A primeira altura {altura_1} metros é a maior altura!")
    # Imprima na tela A primeira altura __ metros é a maior altura!
elif altura_2 > altura_1 and altura_2 > altura_3:
# Então Se a variável altura_2 for maior que a variável altura_1 e a variável altura_2 for maior que a variável altura_3
    print(f"A segunda altura {altura_2} metros é a maior altura!")
    # Imprima na tela A segunda altura __ metros é a maior altura!
elif altura_3 > altura_2 and altura_3 > altura_1:
# Então Se a variável altura_3 for maior que a variável altura_2 e a variável altura_3 for maior que a variável altura_1
    print(f"A terceira altura {altura_3} metros é a maior altura!")
    # Imprima na tela A terceira altura __ metros é a maior altura!
else: # Senão
    print("Tente novamente!")
    # Imprima na tela Tente novamente!
