# Construa um algoritmo que receba o código e o total de vendas do vendedor,
# calcule a comissão conforme a tabela e informe o código e a comissão do
# vendedor.

# |     Total de Vendas     | Comissão |
# |        Até 100,00       |    0%    |
# | Acima 100,00 até 350,00 |    5%    |
# |     Acima de 350,00     |   10%    |

while True: # Enquanto for Verdadeiro
    codigo_input = input("Digite o código do vendedor (4 digitos): ")
    # A variável codigo_input recebe um numero de 4 digitos como texto

    if not codigo_input.isdigit() or len(codigo_input) != 4:
    # Se a variável codigo_input não for um texto com dígitos numéricos ".isdigit()"
    # ou a quantidade de digitos for diferente de 4
        print("Erro! O código do vendedor deve ter exatamente 4 dígitos numéricos!")
        # Imprima na tela Erro! O código do vendedor deve ter exatamente...
        continue # Para a iteração atual e passa para o próximo bloco

    codigo = int(codigo_input)
    # A variável codigo recebe a variável codigo_input convertida como um número
    # inteiro
        
    if codigo <= 0: # Se a variável codigo for menor ou igual a zero. 
        print("Erro! O código do vendedor não pode ser menor que zero!")
        # Imprimir na tela "Erro! O código do vendedor não pode ser...
    elif codigo < 1000 or codigo > 1999:
    # Então Se a variável codigo for menor que 1000 ou maior que 1999
        print("Erro! O código do vendedor deve estar entre 1000 e 2000!")
        # Imprima na tela Erro! O código do vendedor deve estar...
    else: # Senão
        break # Sai do 'Loop'!
valor_vendas = 0.0
# Iniciamos a variável valor_vendas recebendo o valor de zero, para evitar
# NameError.

while True: # Enquanto for verdade
    try: # Executa um bloco de código que pode falhar
        valor_vendas_input = input("Digite o valor total de vendas: R$").replace(",", ".")
        # A variável valor_vendas_input recebe e aceita um número decimal por
        # causa do .replace(",", ".")
        valor_vendas = float(valor_vendas_input)
        # A variável valor_vendas recebe a variável valor_vendas_input
        # convertida para um número Real

        if valor_vendas < 0: # Se a variável valor_vendas for menor que 0
            print("O valor de vendas não pode ser negativo!")
            # Imprima na tela O valor de vendas não pode ser um...
            continue # Para a iteração atual e passa para o próximo bloco
        break # Sai do 'Loop'!
    except ValueError: # Captura e Trata o Erro!
        print("Erro! Digite um valor válido para o valor de vendas!")
        # Imprima na tela Erro! Digite um valor válido para o...
        
if valor_vendas <= 100: # Se a variável valor_vendas for menor ou igual
# a 100.
    percentagem = 0 # A variável percentagem recebe o valor zero.
elif valor_vendas <= 350: # Então Se a variável valor_vendas for menor
# ou igual a 350.
    percentagem = 0.05 # A variável percentagem recebe o valor 5%.
else: # Senão
    percentagem = 0.10 # A variável percentagem recebe o valor 10%.

comissao = valor_vendas * percentagem # A variável comissao recebe a
# variável valor_vendas vezes a variável percentagem.
print(f"O código do vendedor é: {codigo:.0f}") # Imprimir na tela
# "O código do vendedor...
print(f"O valor da comissão do vendedor é: R${comissao:.2f}")
# Imprimir na tela "O valor da comissão...

