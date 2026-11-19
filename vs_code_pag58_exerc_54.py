# Faça um algoritmo que receba a matrícula e o salário do funcionário, calcule a gratificação conforme a
# tabela e informe a matrícula, salário a receber e o valor da gratificação do funcionário.

# |         SALÁRIO       | GRATIFICAÇÃO |
# |       Até 500,00      |      15%     |
# | De 500,01 até 1000,00 |      10%     |
# |      Acima de 1000    |       5%     |

while True: # Enquanto for verdadeiro
    matricula = int(input("Digite o número da matrícula do funcionário: "))
    # A variável matricula recebe um número inteiro
    if matricula > 1000 and matricula <= 2000:
    # Se a variável matricula for maior que 1000 e menor ou igual a 2000
        print("O número da matrícula do funcionário foi aceita com sucesso!","{}".format(matricula))
        # Imprimir na tela O número da matrícula do funcionário foi aceita com ...
        break # Sai do 'Loop'!
    else: # Senão
        print("Erro! O número da matricula do funcionário está entre 1000 e 2000!")
        # Imprima na tela Erro! O número da matrícula do funcionário está... 
    
salario = float(input("Digite o valor do salário do funcionário: R$ ").replace(",", "."))
# A variável salario recebe e aceita um número Real decimal por causa do .replace(",", ".")

if salario > 0 and salario <= 500:
# Se a variável salario for maior que 0 e menor ou igual a 500
    gratificacao = salario * 0.15 # A variável gratificacao recebe a variável salario vezes 15%

elif salario > 500 and salario <= 1000:
# Então Se a variável salario for maior que 500 e menor ou igual a 1000
    gratificacao = salario * 0.10 # A variável gratificacao recebe a variável salario vezes 10%
    
elif salario > 1000:
# Então Se a variável salario for maior que 1000
    gratificacao = salario * 0.05 # A variável gratificacao recebe a variável salario vezes 5%
    
salario = salario + gratificacao
# A variável salario recebe a variável salario mais a variável gratificacao

print("O número da matricula do funcionário é:","{}".format(matricula))
# Imprima na tela O número da matrícula do funcionário é...
print("O valor do salário do funcionário é: R$","{:.2f}".format(salario))
# Imprima na tela O valor do salário do funcionário é...
print("O valor da gratificação do funcionário é: R$","{:.2f}".format(gratificacao))
# Imprima na tela O valor da gratificação do funcionário é...
