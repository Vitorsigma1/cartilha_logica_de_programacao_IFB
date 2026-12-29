# Elabore um algoritmo que receba a matrícula e o salário do funcionário.
# Sabe-se que, de acordo com o salário, há uma gratificação conforme tabela
# abaixo. Informar a matrícula e a gratificação.

# |       SALÁRIO      | GRATIFICAÇÃO |
# |  Acima de R$300,00 |       5%     |
# | Abaixo de R$300,00 |      10%     |
# |       R$300,00     |       6%     |

while True:
    matricula_funcionario = int(input("Digite o número da matrícula do funcionário: "))
    # A variável matricula_fincionario recebe um número inteiro que é a matricula do
    # funcionário

    if matricula_funcionario >= 1000 and matricula_funcionario <= 2000:
    # Se o número da matrícula for maior ou igual a 1000 e a matrícula for menor ou
    # igual a 2000
        print(f"O número da matrícula do fincionário foi aceita com sucesso! {matricula_funcionario}")
        # Imnprima na tela O número da matrícula do funcionário foi aceita...
        break # Sai do 'Loop'!
    else: # Senão
        print("Error! O código do vendedor deve estar entre 1000 e 2000!")
        # Imprima na tela Error! O código do vendedor deve estar entre...
   
salario_do_funcionario = float(input("Digite o valor do salário do funcionário: R$").replace(",", "."))
# A variável salario_do_funcionario recebe um número real aceitando ponto e
# vírgula

if salario_do_funcionario > 300:
# Se o salario_do_funcionario for maior que 300
    gratificacao = salario_do_funcionario * 0.05
    # A variável gratificacao recebe a variável salario_do_funcionario vezes
    # 5 por cento

elif salario_do_funcionario < 300:
# Então Se a variável salario_do_funcionario for menor que 300
    gratificacao = salario_do_funcionario * 0.10
    # A variável gratificacao recebe a variável salario_do_funcionario vezes
    # 10 por cento
    
elif salario_do_funcionario == 300:
# Então Se a variável salario_do_funcionario for igual a 300
    gratificacao = salario_do_funcionario * 0.06
    # A variável gratificacao recebe a variável salario_do_funcionario vezes
    # 6 por cento
    
print(f"A matrícula do funcionário é:{matricula_funcionario:.0f}")
# Imprima na tela A matrícula do funcionário é...
print(f"A gratificação de acordo com o salário é: R${gratificacao:.2f}")
# Imprima na tela A gratificação de acordo com o salário é...


    
