# Construa um algoritmo que receba o código e o total de vendas do vendedor,
# calcule a comissão conforme a tabela e informe o código e a comissão do
# vendedor.

# |     Total de Vendas     | Comissão |
# |        Até 100,00       |   0,00%  |
# | Acima 100,00 até 350,00 |   5,00%  |
# |     Acima de 350,00     |  10,00%  |

codigo = int(input("Digite o código do vendedor: "))
valor_vendas = float(input("Digite o valor total de vendas: R$"))

if valor_vendas > 0 and valor_vendas <= 100:
    comissao = valor_vendas - (valor_vendas * 0/100)
    print(f"O código do vendedor é: {codigo:.0f}")
    print(f"O valor da comissão do vendedor é: R${comisssao:.2f}")

elif valor_vendas > 100 and valor_vendas <= 350:
    comissao = valor_vendas - (valor_vendas * 5/100)
    print(f"O código do vendedor é: {codigo:.0f}")
    print(f"O valor da comissão do vendedor é: R${comissao:.2f}")

elif valor_vendas > 350:
    comissao = valor_vendas - (valor_vendas * 10/100)
    print(f"O código do vendedor é: {codigo:.0f}")
    print(f"O valor da comissão do vendedor é: R${comissao:.2f}")

