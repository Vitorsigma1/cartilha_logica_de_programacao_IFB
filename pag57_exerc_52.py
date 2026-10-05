# Faça um algoritmo que receba o nome, o salário do funcionário e calcule os
# descontos conforme a tabela e informe o nome, o salário a receber e os
# descontos (separados) do funcionário.

# |       Salário        | INSS  |   IR  |
# |      Até 500,00      | 3,00% | 2,00% |
# | De 500,01 até 950,00 | 5,00% | 4,00% |
# |   Acima de 950,00    | 7,00% | 6,00% |

while True:
    nome = input("Digite o nome do funcionário: ")
    if nome.replace(" ", "").isalpha(): # O .replace(" ", "") é para aceitar os espaços
        # de um nome e o .isalpha() é para aceitar apenas letras!
        print(f"Nome aceito com sucesso: {nome}")
        break
    else:
        print("Erro! Digite o nome correto!")
        
salario = float(input("Digite o valor do salário do funcionário: R$").replace(',', '.'))

if salario > 0 and salario <= 500:
    desconto_inss = salario * (3/100) #INSS
    desconto_ir = salario * (2/100) #IR
    receber = salario - (desconto_inss + desconto_ir)
    print(f"O nome do funcionário é: {nome}")
    print(f"O salário a receber é: R${receber:.2f}")
    print(f"O desconto do INSS é: R${desconto_inss:.2f}")
    print(f"O desconto do IR é: R${desconto_ir:.2f}")

elif salario > 500 and salario <= 950:
    desconto_inss = salario * (5/100)
    desconto_ir = salario * (4/100)
    receber = salario - (desconto_inss + desconto_ir)
    print(f"O nome do funcionário é: {nome}")
    print(f"O salário a receber é: R${receber:.2f}")
    print(f"O desconto do INSS é: R${desconto_inss:.2f}")
    print(f"O desconto do IR é: R${desconto_ir:.2f}")

elif salario > 950:
    desconto_inss = salario * (7/100)
    desconto_ir = salario * (6/100)
    receber = salario - (desconto_inss + desconto_ir)
    print(f"O nome do funcionário é: {nome}")
    print(f"O salário a receber é: R${receber:.2f}")
    print(f"O desconto do INSS é: R${desconto_inss:.2f}")
    print(f"O desconto do IR é: R${desconto_ir:.2f}")

    
