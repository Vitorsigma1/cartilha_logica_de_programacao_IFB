# Faça um algoritmo que receba o salário de um funcionário, calcule e mostre o novo salário, sabendo-se
# que este sofreu um aumento de 25%. Este aumento é válido para os funcionários com mais de cinco anos de
# serviço.

salario = float(input("Digite o salário do funcionário: R$").replace(",", "."))
# A variável salario recebe o valor do salário como um número decimal por causa
# do 'float' e também o '.replace(",", ".")' faz com que sela eliminado o ponto e
# a virgula caso o usuário utilize.
tempo_servico = float(input("Digite o tempo de serviço do funcionário: ").replace(",", "."))
# A variável 'tempo_servico' recebe um número inteiro representando o tempo de
# serviço do funcionário.
if tempo_servico >= 5: # Se a variável 'tempo_servico for menor ou igual a 5...
    aumento = salario * (25/100)# A variável 'aumento' recebe o salario vezes 25%
    # de aumento
    novo_salario = salario + aumento # A variável 'novo_salario' recebe o salario mais
    # o aumento!
    print("O novo salário do funcionário é de R$", "{:.2f}".format(novo_salario))
    # Imprima na tela o valor do novo salário.
else: # Senão...
    print("Você ainda não tem direito ao aumento de salário!")
    # Imprima na tela você ainda não tem direito ao aumanto de salário.
    