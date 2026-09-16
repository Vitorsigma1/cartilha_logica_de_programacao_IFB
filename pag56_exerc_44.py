# Crie um algoritmo que receba o salário de um funcionário, calcule e mostre o
# salário a receber, sabendo-se que esse funcionário tem gratificação de 5%
# sobre o salário-base. Pagará imposto de 7% sobre o salário, o funcionário
# cujo salário mais a gratificação ultrapassar R$1000,00.

salario = float(input("Digite o salário do funcionário: R$ "))
salario_novo = (salario * 0.05) + salario

if salario_novo >= 1000:
    imposto = salario_novo - (salario_novo * 0.07)
    print(f"O salário do funcionário menos imposto é R${imposto:.2f}")
else:
    print(f"O salario do funcionário é R${salario_novo:.2f}")
