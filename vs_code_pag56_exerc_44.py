# Crie um algoritmo que receba o salário de um funcionário, calcule e mostre o salário a receber,
# sabendo-se que esse funcionário tem gratificação de 5% sobre o salário base. Pagará imposto de 7% sobre
# o salário, o funcionário cujo salário mais a gratificação ultrapassar R$1000,00.

salario = float(input("Digite o seu salário: R$"))
salario_novo = (salario * 0.05) + salario

if salario_novo >= 1000:
    imposto = salario_novo - (salario_novo * 0.07)
    print("O seu novo salário menos imposto é: R$","{:.2f}".format(imposto))
else:
    print("O seu novo salário é R$","{:.2f}".format(salario_novo))
    