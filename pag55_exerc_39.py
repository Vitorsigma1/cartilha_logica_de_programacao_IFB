# Elabore um algoritmo que receba o código, o valor unitário e a quantidade de
# mercadoria adquirida. Calcule 6% de descontos somente para o total da compra
# que ultrapassar a R$100,00. Ao final mostre o código, o total a pagar com e
# sem desconto e o valor do desconto.

codigo = float(input("Digite o código de 6 digitos do produto: "))
valor_unitario = float(input("Digite o valor unitário do produto: R$ "))
quantidade = int(input("Digite a quantidade de produto comprado: "))
total_compra = valor_unitario * quantidade

if total_compra >= 100:
    descontos = total_compra - (total_compra * 0.06)
    print(f"O código do produto é: {codigo:.0f}")
    print(f"O total a pagar é: R$ {total_compra:.2f}")
    print(f"Total a pagar com desconto é: R$ {descontos:.2f}")
else:
    print(f"O código do produto é: {codigo:.0f}")
    print(f"O total a pagar é: R$ {total_compra:.2f}")
    print(f"Compras abaixo de R$100,00, não ganham desconto!")
    
