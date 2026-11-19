# Construa um algoritmo que receba o código e o total de vendas do vendedor, calcule a comissão conforme
# a tabela e informe o código e a comissão do vendedor.

# |           Tabela           | Comissão |
# |          Até 100,00        |   0,00%  |
# | Acima de 100,00 até 350,00 |   5,00%  |
# |      Acima de 350,00       |   10,00% |

while True: # Enquanto for verdadeiro
    codigo = int(input("Digite o código do vendedor: ")) # A variável codigo recebe um numero inteiro
    # digitado pelo usuário
    if codigo > 0 and codigo != 0: # Se a variável codigo for maior ou diferente de zero 
        print("Código aceito com Sucesso:", "{}".format(codigo)) # Imprimir na tela
        # "Código aceito com Sucesso:...
        break # Sai do 'Loop'!
    else: # Senão
        print("Erro! O código do vendedor não pode ser menor que zero!") 
        # Imprimir na tela "Erro! O código do vendedor não pode...

total_vendas = float(input("Digite o Total de Vendas: ").replace(",", ".")) 
# A variável total_vendas recebe e aceita um número decimal por causa do .replace(",", ".")
if total_vendas <= 100: # Se a variável total_vendas for menor ou igual a 100
    percentagem = 0 # A variável percentagem recebe o valor zero.
elif total_vendas > 100 and total_vendas < 350: # Então Se a variável total_vendas for menor ou
    # igual a 350.
    percentagem = 0.05 # A variável percentagem recebe o valor 5%. 
elif total_vendas >= 350: # Então se a variável total_vendas for maior que 350.
    percentagem = 0.10 # A variável percentagem recebe o valor 10%.
    
comissao = total_vendas * percentagem # A variável comissao recebe a variável total_vendas vezes a
# variável percentagem.
print("O código do vendedor é:", "{}".format(codigo)) 
# Imprimir na tela "O código do vendedor é...
print("A comissão do vendedor é:", "{:.2f}".format(comissao)) 
# Imprimir na tela "A comissão do vendedor é...
