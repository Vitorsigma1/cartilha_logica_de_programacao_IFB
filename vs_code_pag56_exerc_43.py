# Faça um algoritmo que receba o salário de um funcionário, calcule e mostre o novo salário, sabendo-se
# que este sofreu um aumento de 25%. Este aumento é válido para os funcionários com mais de cinco anos de
# serviço.

salario = float(input("Digite o salário do funcionário: R$").replace(",", "."))
tempo_servico = float(input("Digite o tempo de serviço do funcionário: ").replace(",", "."))

if tempo_servico >= 5:
    novo_salario = salario + (salario * (25/100))
    print("O novo salário do funcionário é de R$", "{:.2f}".format(novo_salario))
else:
    print("Você ainda não tem direito ao aumento de salário!")
