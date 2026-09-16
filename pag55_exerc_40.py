# Escreva um algoritmo que receba o número da conta, o nome, o endereço e o
# consumo em kw/h, informe o número da conta, o nome e o endereço da conta de
# luz em que o consumo for inferior a 100kw/h.

numero_conta = float(input("Digite o número da conta de energia elétrica: "))
nome_usuario = str(input("Digite o nome do usuário: "))
endereco = str(input("Digite o endereço do usuário: "))
consumo = float(input("Digite o valor do consumo de energia em kw/h: "))

if consumo <= 100:
    print(f"O número da conta é: {numero_conta:.0f}")
    print(f"O nome do usuário é: {nome_usuario}")
    print(f"Endereço do usuário: {endereco}")
else:
    print(f"O seu consumo é maior que 100kw/h: {consumo:.0f}kw/h")

