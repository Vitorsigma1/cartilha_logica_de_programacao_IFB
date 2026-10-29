# Faça um algoritmo que receba o nome, o salário do funcionário e calcule os
# descontos conforme a tabela e informe o nome, o salário a receber e os
# descontos (separados) do funcionário.

# |       Salário        | INSS  |   IR  |
# |      Até 500,00      | 3,00% | 2,00% |
# | De 500,01 até 950,00 | 5,00% | 4,00% |
# |   Acima de 950,00    | 7,00% | 6,00% |

while True: # Enquanto for verdadeiro.
    nome = input("Digite o nome do funcionário: ") # A variável nome recebe o
    # nome do funcionário digitado pelo usuário.
    if nome.replace(" ", "").isalpha(): # O .replace(" ", "") é para aceitar os
        # espaços de um nome e o .isalpha() é para aceitar apenas letras 'se'
        # para a variável nome!
        print(f"Nome aceito com sucesso: {nome}")
        # Imprima na tela "Nome aceito com...
        break # Sai do 'Loop'!
    else: # Então.
        print("Erro! Digite o nome correto!") # Imprima na tela "Erro! Digite
        # o nome correto! ...
        
salario = float(input("Digite o valor do salário do funcionário: R$").replace(',', '.'))
# A variável salario recebe um número decimal com vírgula ou ponto que é o
# valor do salario do funcionário digitado pelo usuário.

if salario > 0 and salario <= 500: # Se a variável salário for maior que zero e
# menor ou igual a 500.
    desconto_inss = salario * 0.03 # A variável desconto_inss recebe o valor de
    # 3% de desconto no salário.
    desconto_ir = salario * 0.02 # A variável desconto_ir recebe o valor de 2% de
    #desconto no salário.
    receber = salario - (desconto_inss + desconto_ir) # A variável receber recebe o
    # salario menos o desconto de 3% e 2%.
    
elif salario > 500 and salario <= 950:
# Então se a variável salario for maior que 500 e menor ou igual a 950.
    desconto_inss = salario * 0.05 # A variável desconto_inss recebe 5% de
    # desconto sobre o valor da variável salario.
    desconto_ir = salario * 0.04 # A variável desconto_ir recebe 4% de
    # desconto sobre o valor da variável salario.
    receber = salario - (desconto_inss + desconto_ir) # A variável receber recebe
    # subtração sobre o valor da variável salario o valor da variável
    # desconto_inss mais a variável desconto_ir.
    
elif salario > 950: # Então se a variável salario for maior que 950.
    desconto_inss = salario * 0.07 # A variável desconto_inss recebe 7% de
    # desconto sobre a variável salario.
    desconto_ir = salario * 0.06 # A variável desconto_ir recebe 6% de desconto
    # sobre a variável salario.
    receber = salario - (desconto_inss + desconto_ir) # A variável receber recebe
    # subtração sobre o valor da variável salario o valor da variável
    # desconto_inss mais a variável desconto_ir.

    print(f"O nome do funcionário é: {nome}")
    # Imprimir na tela "O nome do funcionário...
    print(f"O salário a receber é: R${receber:.2f}")
    # Imprimir na tela "O salário a receber...
    print(f"O desconto do INSS é: R${desconto_inss:.2f}")
    # Imprimir na tela "O desconto do INSS...
    print(f"O desconto do IR é: R${desconto_ir:.2f}")
    # Imprimir na tela "O desconto do IR...
    

    
