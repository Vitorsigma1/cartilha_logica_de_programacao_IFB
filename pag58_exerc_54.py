# Faça um algoritmo que receba a matrícula e o salário do funcionário, calcule a
# gratificação conforme a tabela e informe a matrícula, salário a receber e o
# valor da gratificação do funcionário.

# |        SALÁRIO        | GRATIFICAÇÃO |
# |       Até 500,00      |      15%     |
# | De 500,01 até 1000,00 |      10%     |
# |    Acima de 1000,00   |       5%     |

while True: # Enquanto for Verdadeiro
    matricula = int(input("Digite o número da matrícula do funcionário: "))
    # A variável matricula recebe um número inteiro que é a matrícula do
    # funcionário

    if matricula >= 1000 and matricula <= 2000:
    # Se o número da matricula for maior ou igual a 1000 e a matricula for menor
    # ou igual a 2000
        print(f"O número da matrícula do funcionário foi aceita com sucesso! {matricula}")
        # Imprima na tela O número da matrícula do funcionário foi aceita...
        break # Sai do 'Loop'!
    else: # Senão
        print("Error! O código do vendedor deve estar entre 1000 e 2000!")
        # Imprima na tela Error! O código do vendedor deve estar entre...

salario = float(input("Digite o valor do salario do funcionário: R$ ").replace(",", "."))
# A variável salario recebe um número Real aceitando ponto e virgula

if salario > 0 and salario <= 500:
# Se o salario for maior que 0 e menor ou igual a 500
    gratificacao = salario * 0.15
    # A variável gratificacao recebe a variavel salario vezes 15 por cento
    
elif salario > 500 and salario <= 1000:
# Então Se a variável salario for maior que 500 e menor ou igual a 1000
    gratificacao = salario * 0.10
    # A variável gratificacao recebe a variável salario vezes 10 por cento

elif salario > 1000:
# Então Se a variável salario for maior que 1000
    gratificacao = salario * 0.05
    # A variável gratificacao recebe a variável salario vezes 5 por cento

salario = salario + gratificacao
# A variável salario recebe a variável salario mais a variável gratificacao

print(f"O número da matrícula do funcionário é: {matricula}")
# Imprima na tela O número da matrícula do funcionário é...
print(f"O valor do salário do funcionário é de R${salario:.2f}")
# Imprima na tela O valor do salário do funcionário é...
print(f"O valor da gratificação do funcionário é de R${gratificacao:.2f}")
# Imprima na tela O valor da gratificação do funcionário é...
    
