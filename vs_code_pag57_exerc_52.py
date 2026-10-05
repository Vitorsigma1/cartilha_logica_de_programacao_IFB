# Faça um algoritmo que receba um nome e o salário do funcionário, calcule os decontos conforme a tabela 
# e informe o nome, o salário a receber e os descontos (separados) do funcionário.

# |        Salário       |  INSS |   IR  |
# |      Até 500,00      | 3,00% | 2,00% |
# | De 500,01 até 950,00 | 5,00% | 4,00% |
# |    Acima de 950,00   | 7,00% | 6,00% |

while True:
    nome = input("Digite o nome do funcionário: ")
    if nome.replace(" ", "").isalpha():
        print("Nome aceito com sucesso!", "{}".format(nome))
        break
    else:
        print("Erro! Digite o nome correto do funcionário!")
    
salario = float(input("Digite o salário do funcionário: R$").replace(',', '.'))

if salario > 0 and salario <= 500:
    desconto_inss = salario * 3/100
    desconto_ir = salario * 2/100
    receber = salario - (desconto_inss + desconto_ir)
    print("O nome do funcionário é: ", "{}".format(nome))
    print("O salário a receber é: R$", "{:.2f}".format(receber))
    print("O valor do desconto do INSS é: R$", "{:.2f}".format(desconto_inss))
    print("O valor do desconto do IR é: R$", "{:.2f}".format(desconto_ir))
    
elif salario > 500 and salario <= 950:
    desconto_inss = salario * 5/100
    desconto_ir = salario * 4/100
    receber = salario - (desconto_inss + desconto_ir)
    print("O nome do funcionário é: ", "{}".format(nome))
    print("O salário a receber é: R$", "{:.2f}".format(receber))
    print("O valor do desconto do INSS é: R$", "{:.2f}".format(desconto_inss))
    print("O valor do desconto do IR é: R$", "{:.2f}".format(desconto_ir))

elif salario > 950:
    desconto_inss = salario * 7/100
    desconto_ir = salario * 6/100
    receber = salario - (desconto_inss + desconto_ir)
    print("O nome do funcionário é: ", "{}".format(nome))
    print("O salário a receber é: R$", "{:.2f}".format(receber))
    print("O valor do desconto do INSS é: R$", "{:.2f}".format(desconto_inss))
    print("O valor do desconto do IR é: R$", "{:.2f}".format(desconto_ir))
          
