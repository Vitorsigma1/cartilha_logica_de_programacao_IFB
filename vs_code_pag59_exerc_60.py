# Elabore um algoritmo que receba a matrícula e o salário do funcionário. Sabendo-se que, de acordo com o
# salário, há uma gratificação conforme tabela abaixo. Informar a matrícula e a gratificação.

# |       SALÁRIO      | GRATIFICAÇÃO |
# |  Acima de R$300,00 |      5%      |
# | Abaixo de R$300,00 |     10%      |
# |      R$300,00      |      6%      |

while True: # Enquanto for verdadeiro
    matricula = input("Digite o número da matrícula do vendedor: ")
    # A variável matricula recebe o número da matrícula do vendedor
    if matricula > 1000 and matricula <= 2000:
    # Se a variável matricula for maior que 1000 e a variável matricula for menor ou igual a 2000  
        print("O número da matricula do funcionário foi aceita com sucesso!", "{}".format(matricula))
        # Imprima na tela O número da matrícula do funcionário foi aceita com sucesso!
        break # Sai do 'Loop'
    else: # Senão
        print("Erro! O número da matrícula do funcionário está entre 1000 e 2000!")
        # Imprima na tela Erro! O número da matrícula do funcionário está entre 1000 e 2000!

salario_funcionario = float(input("Digite o valor do salário do funcionário: R$").replace(",", "."))
# A variável salario_funcionario recebe um valor decimal com ponto ou vírgula

if salario_funcionario > 300:
# Se a variável salario_funcionario for maior que 300
    gratificacao = salario_funcionario * 0.05
    # A variável gratificacao recebe a variável salario_funcionario vezes 5%

elif salario_funcionario < 300:
# Senão se a variável salario_funcionario for menor que 300
    gratificacao = salario_funcionario * 0.10
    # A variável gratificacao recebe a variável salario_funcionario vezes 10%
    
elif salario_funcionario == 300:
# Senão se a variável salario_funcionario for igual a 300
    gratificacao = salario_funcionario * 0.06
    # A variável gratificacao recebe a variável salario_funcionario vezes 6%
    
print("O número da matrícula do funcionário é:", "{}".format(matricula))
# Imprima na tela O número da matrícula do funcionário é:
print("O valor da gratificação do funcionário é: R$", "{:.2f}".format(gratificacao))
# Imprima na tela O valor da gratificação do funcionário é: R$