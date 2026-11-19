# Crie um algoritmo que receba dois pesos e mostre quando o primeiro peso for
# maior que o segundo.

peso_1 = float(input("Digite um valor para primeiro peso em kg: ").replace(",", "."))
# A variável peso_1 recebe um número Real e aceita valores decimais com ponto ou vírgula
peso_2 = float(input("Digite um valor para segundo peso em kg: ").replace(",", "."))
# A variável peso_2 recebe um número Real e aceita valores decimais com ponto ou vírgula

if peso_1 > peso_2: # Se a variável peso_1 for maior que a variável peso_2
    print(f"O primeiro peso {peso_1}kg é maior que o segundo peso {peso_2}kg!")
    # Imprima na tela O primeiro peso é maior que o segundo peso!
else: # Senão
    print("O primeiro peso não é maior que o segundo peso!")
    # Imprima na tela O primeiro peso é maior que o segundo peso!
    print("Tente novamente!")
    # Imprima na tela Tente novamente!
    
