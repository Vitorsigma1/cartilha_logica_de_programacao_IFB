# Construa um algoritmo que receba o código e o total de vendas do vendedor,
# calcule a comissão conforme a tabela e informe o código e a comissão do
# vendedor.

# |     Total de Vendas     | Comissão |
# |        Até 100,00       |    0%    |
# | Acima 100,00 até 350,00 |    5%    |
# |     Acima de 350,00     |   10%    |

while True: # Enquanto for verdadeiro.
    codigo = int(input("Digite o código do vendedor: ")) # A variável
    # codigo recebe um numero inteiro digitado pelo usuário.
    if codigo > 0 or codigo != 0: # Se a variável codigo for maior ou
        # diferente de zero. 
        print(f"Código aceito com sucesso: {codigo}") # Imprimir na tela
        # "Código aceito...
        break # Sai do 'Loop'!
    else: # Então
        print("Erro! O código do vendedor não pode ser menor que zero!")
        # Imprimir na tela "Erro! O código do vendedor não ...
valor_vendas = float(input("Digite o valor total de vendas: R$").replace(",", "."))
# A variável valor_vendas recebe um número decimal digitado pelo usuário
# representando o valor das vendas.

if valor_vendas <= 100: # Se a variável valor_vendas for menor ou igual
    # a 100.
    percentagem = 0 # A variável percentagem recebe o valor zero.
elif valor_vendas <= 350: # Então se a variável valor_vendas for menor
    # ou igual a 350.
    percentagem = 0.05 # A variável percentagem recebe o valor 5%.
elif valor_vendas > 350: # Então se a variável valor_vendas for maior
    # que 350.
    percentagem = 0.10 # A variável percentagem recebe o valor 10%.

comissao = valor_vendas * percentagem # A variável comissao recebe a
# variável valor_vendas vezes a variável percentagem.
print(f"O código do vendedor é: {codigo:.0f}") # Imprimir na tela
# "O código do vendedor...
print(f"O valor da comissão do vendedor é: R${comissao:.2f}")
# Imprimir na tela "O valor da comissão...

