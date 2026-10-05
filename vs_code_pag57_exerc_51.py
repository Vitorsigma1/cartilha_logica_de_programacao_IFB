# Escreva um algoritmo que receba o código, o preço, e o tamanho da camiseta. Sabe-se que de acordo com
# o tamanho há um desconto conforme tabela abaixo:

# | Tamanho | Desconto | Código |
# |   "G"   |   "10%"  | 102030 |
# |   "M"   |   "20%"  | 102040 |
# |   "P"   |   "30%"  | 102050 |

while True:
    codigo = int(input("Digite o código do produto: "))
    if codigo == 102030 or codigo == 102040 or codigo == 102050:
        print("O código foi aceito com sucesso!")
        break
    else:
        print("Erro! Digite o código correto!")
        
preco = float(input("Digite o preço da camiseta: R$").replace(',', '.'))

while True:
    tamanho_camiseta = str(input("Digite o tamanho da camiseta: ").strip().title())
    if tamanho_camiseta == "G" and codigo == 102030:
        desconto = preco - (preco * 0.10)
        print("O preço da camiseta com desconto é: R$", "{:.2f}".format(desconto))
        break
    elif tamanho_camiseta == "M" and codigo == 102040:
        desconto = preco - (preco * 0.20)
        print("O preço da camiseta com desconto é: R$", "{:.2f}".format(desconto))
        break
    elif tamanho_camiseta == "P" and codigo == 102050:
        desconto = preco - (preco * 0.30)
        print("O preço da camiseta com desconto é: R$", "{:.2f}".format(desconto))
        break
    else:
        print("Erro! O tamanho da camiseta não corresponde ao código!")

