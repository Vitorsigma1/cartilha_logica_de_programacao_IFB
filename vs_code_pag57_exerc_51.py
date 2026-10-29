# Escreva um algoritmo que receba o código, o preço, e o tamanho da camiseta. Sabe-se que de acordo com
# o tamanho há um desconto conforme tabela abaixo:

# | Tamanho | Desconto | Código |
# |   "G"   |   "10%"  | 102030 |
# |   "M"   |   "20%"  | 102040 |
# |   "P"   |   "30%"  | 102050 |

while True: # Enquanto verdadeiro.
    codigo = int(input("Digite o código do produto: "))
    # Variável codigo recebe um número inteiro do usuário.
    if codigo == 102030 or codigo == 102040 or codigo == 102050:
    # Se a variável codigo for igual à 102030 ou 102040 ou 102050.    
        print("O código foi aceito com sucesso!") # Imprimir na tela "O código foi aceito com sucesso"...
        break # Sai deste 'Loop'!
    else: # Senão!
        print("Erro! Digite o código correto!") # Imprime na tela "Erro! Digite o código correto!...
        
preco = float(input("Digite o preço da camiseta: R$").replace(',', '.'))
# Variável preco recebe o preço da camiseta do usuário e
# .replace(',', '.') trata o valor da variável preco para aceitar ponto ou
# virgula.
while True: # Enquanto for verdadeiro.
    tamanho_camiseta = str(input("Digite o tamanho da camiseta: ").strip().title())
    # A variável tamanho_camiseta recebe uma letra que corresponde ao tamanho da
    # camiseta, o método .strip() remove os espaços extras e o método .title()
    # deixa maiúscula a primeira letra de cada palavra.
    
    if tamanho_camiseta == "G" and codigo == 102030:
    # Se a variável tamanho_camiseta for igual a "G" e a variável codigo for
    # igual a 102030.
        desconto = preco - (preco * 0.10) # A variável desconto recebe a variável
        # preco com desconto de 10%.
        print("O preço da camiseta com desconto é: R$", "{:.2f}".format(desconto))
        # Imprima na tela "O preço da camiseta com ...
        break # Sai deste 'Loop'!
    
    elif tamanho_camiseta == "M" and codigo == 102040:
    # Então se a variável tamanho_camiseta for igual a "M" e a variável codigo for
    # igual a 102040.    
        desconto = preco - (preco * 0.20) # A variável desconto recebe a variável
        # preco com desconto de 20%.
        print("O preço da camiseta com desconto é: R$", "{:.2f}".format(desconto))
        # Imprima na tela "O preço da camiseta com ...
        break # Sai deste 'Loop'!
    
    elif tamanho_camiseta == "P" and codigo == 102050:
    # Então se a variável tamanho_camiseta for igual a "P" e a variável codigo for
    # igual a 102050.    
        desconto = preco - (preco * 0.30) # A variável desconto recebe a variável
        # preco com desconto de 30%.
        print("O preço da camiseta com desconto é: R$", "{:.2f}".format(desconto))
        # Imprima na tela "O preço da camiseta com deconto ...
        break # Sai deste 'Loop'!
    else: # Senão!
        print("Erro! O tamanho da camiseta não corresponde ao código!")
        # Imprima na tela "Erro! O tamanho da camiseta não corresponde ...
