# Escreva um algoritmo que receba o código, o preço e o tamanho da camiseta.
# Sabe-se que de acordo com o tamanho há um desconto conforme tabela abaixo.
# Informar o código, e o valor do desconto.

# | Tamanho | Desconto | Código |
# |   "G"   |    10%   | 102030 |
# |   "M"   |    20%   | 102040 |
# |   "P"   |    30%   | 102050 |

while True: # Enquanto verdadeiro
    codigo = int(input("Digite o codigo da camiseta: ")) # Variável codigo recebe um número inteiro do usuário
    if codigo == 102030 or codigo == 102040 or codigo == 102050: # Se a variável codigo for igual à 102030 e etc:
        print("Código aceito com sucesso!")# Imprimir na tela essa mensagem!
        break # Sai deste 'Loop'!
    else: # Senão!
        print("Erro! Digite o código correto!") # Imprime na tela essa mensagem!
        
preco = float(input("Digite o preço da camiseta: R$").replace(',', '.'))# Variável preco recebe o preço da camiseta do usuário.
#.replace(',', '.') - trata o valor da variável preco para aceitar ponto ou virgula.
while True:
    tamanho_camiseta = str(input("Digite o tamanho da camiseta: ").strip().title())#.strip() remove os expaços extras e o
    #.title() deixa maiúscula a primeira letra de cada palavra.
    
    if tamanho_camiseta == "G" and codigo == 102030:#
        desconto = preco - (preco * 0.10)
        print(f"O preço da camiseta tamanho G com desconto é: R${desconto:.2f}")
        break
    elif tamanho_camiseta == "M" and codigo == 102040:
        desconto = preco - (preco * 0.20)
        print(f"O preço da camiseta tamanho M com desconto é: R${desconto:.2f}")
        break
    elif tamanho_camiseta == "P" and codigo == 102050:
        desconto = preco - (preco * 0.30)
        print(f"O preço da camiseta tamanho P com desconto é: R${desconto:.2f}")
        break
    else:
        print("Erro! Esse tamanho de camiseta não corresponde ao código!")


