# Escreva um algoritmo que receba o número da conta, o nome, o endereço e o consumo em kw/h, informe o
# número da conta, o nome e o endereço da conta de luz em que o consumo for inferior a 100kw/h.

numero_conta = float(input("Digite o número da sua conta de energia elétrica: "))
nome_usuario = str(input("Digite o nome do usuário: "))
endereco = str(input("Digite o endereço do usuário: "))
consumo = float(input("Digite o consumo em kw/h: "))

if consumo <= 100:
    print("O número da conta é:", "{:.0f}".format(numero_conta))
    print("O nome do usuário é:", "{}".format(nome_usuario))
    print("O endereço do usuário é:", "{}".format(endereco))
else:
    print("O seu consumo é maior que 100kw/h!", "{:.0f}".format(consumo),"kw/h!")

