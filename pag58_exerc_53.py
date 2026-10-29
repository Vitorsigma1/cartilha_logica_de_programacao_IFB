# Construa um algoritmo que receba o código e o total de vendas do vendedor,
# calcule a comissão conforme a tabela e informe o código e a comissão do
# vendedor.

# |     Total de Vendas     | Comissão |
# |        Até 100,00       |    0%    |
# | Acima 100,00 até 350,00 |    5%    |
# |     Acima de 350,00     |   10%    |

while True:
    codigo_input = input("Digite o código do vendedor (4 digitos): ") # A variável
    # codigo_input recebe um numero de 4 digitos com texto digitado pelo usuário.

    if not codigo_input.isdigit() or len(codigo_input) != 4:
        print("Erro! O código do vendedor deve ter exatamente 4 dígitos numéricos!")
        continue
    codigo = int(codigo_input)
        
    if codigo <= 0: # Se a variável codigo for menor ou igual a zero. 
        print("Erro! O código do vendedor não pode ser menor que zero!")
        # Imprimir na tela "Erro! O código do vendedor não ...
    elif codigo < 1000 or codigo > 1999:
        print("Erro! O código do vendedor deve estar entre 1000 e 2000!")
    else:
        break
valor_vendas = 0.0 # Iniciamos a variável para evitar NameError.

while True:
    try:
        valor_vendas_input = input("Digite o valor total de vendas: R$").replace(",", ".")
        # A variável valor_vendas recebe um número decimal digitado pelo usuário.
        valor_vendas = float(valor_vendas_input)

        if valor_vendas < 0:
            print("O valor de vendas não pode ser negativo!")
            continue
        break
    except ValueError:
        print("Erro! Digite um valor válido para o valor de vendas!")
                                            
if valor_vendas <= 100: # Se a variável valor_vendas for menor ou igual
# a 100.
    percentagem = 0 # A variável percentagem recebe o valor zero.
elif valor_vendas <= 350: # Então se a variável valor_vendas for menor
# ou igual a 350.
    percentagem = 0.05 # A variável percentagem recebe o valor 5%.
else:
    percentagem = 0.10 # A variável percentagem recebe o valor 10%.

comissao = valor_vendas * percentagem # A variável comissao recebe a
# variável valor_vendas vezes a variável percentagem.
print(f"O código do vendedor é: {codigo:.0f}") # Imprimir na tela
# "O código do vendedor...
print(f"O valor da comissão do vendedor é: R${comissao:.2f}")
# Imprimir na tela "O valor da comissão...

