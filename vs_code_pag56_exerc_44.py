# Crie um algoritmo que receba o salário de um funcionário, calcule e mostre o salário a receber,
# sabendo-se que esse funcionário tem gratificação de 5% sobre o salário base. Pagará imposto de 7% sobre
# o salário, o funcionário cujo salário mais a gratificação ultrapassar R$1000,00.

salario_input = input("Digite o seu salário: R$").replace(",", ".")
# A variável salário recebe um valor que pode utilizar vírgula ou ponto como
# sinal de decimal.
salario = float(salario_input) # A variável salario recebe o valor da variavel
# salario_input convertido para um número decimal.
salario_novo = (salario * 0.05) + salario # A variável salario_novo recebe a
# porcentagem mais o valor salario inicial.

if salario_novo >= 1000: # Se a variável salario_novo for maior ou igual a 1000.
    imposto = salario_novo - (salario_novo * 0.07) # A variável imposto recebe
    # variável salario_novo menos a porcentagem.
    print("O seu novo salário menos imposto é: R$","{:.2f}".format(imposto))
    # Imprima na tela "O salário do funcionário menos imposto é R$".
else:
    print("O seu novo salário é R$","{:.2f}".format(salario_novo))
    # Imprima na tela "O salário do funcionário é R$".
    