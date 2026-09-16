# Elabore um algoritmo que receba o código, o valor unitário e a quantidade de mercadoria adquirida.
# Calcule 6% de descontos somente para o total da compra que ultrapassar a R$100,00. Ao final mostre o
# código, o total a pagar com e sem desconto e o valor do desconto.

codigo = float(input("Digite o código de seis digitos do produto: "))
valor_unitario = float(input("Digite o valor de um produto: R$"))
quantidade = int(input("Digite a quantidade de produtos: "))
total_compra = valor_unitario * quantidade

if total_compra >= 100:
    desconto = total_compra - (total_compra * 0.06)
    print("O código do produto é:", "{:.0f}".format(codigo))
    print("O total a pagar é: R$", "{:.2f}".format(total_compra))
    print("O total a pagar com desconto é: R$", "{:.2f}".format(desconto))
else:
    print("O código do produto é:", "{:.0f}".format(codigo))
    print("O total a pagar é: R$", "{:.2f}".format(total_compra))
    print("Compras abaixo de R$100,00, não ganham desconto!")
    
    
    
