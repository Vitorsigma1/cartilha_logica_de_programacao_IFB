# Construa um algoritmo que receba o código e o total de vendas do vendedor,
# calcule a comissão conforme a tabela e informe o código e a comissão do
# vendedor.

# |     Total de Vendas     | Comissão |
# |        Até 100,00       |     0%   |
# | Acima 100,00 até 350,00 |     5%   |
# |     Acima de 350,00     |    10%   |

# 1 - Pergunte: Qual é o código do vendedor?
# 2 - variável->codigo: O número do código do vendedor é: ...

# 3 - Se o código do vendedor tiver mais que 4 dígitos?
# Escreva: Erro! O código do vendedor tem mais que 4 dígitos.

# 4 - Se o código for um número negativo (codigo < que 0).
# Escreva: Erro! O código do vendedor não pode ser um número negativo!

# 5 - Se o código for < 2000 e > 3999.
# Escreva: Erro! O código do vendedor deve estar entre 2000 e 4000!

# 6 - Então, escreva: Código do vendedor aceito com Sucesso!

# 7 - Pergunte: Qual é o total de vendas do vendedor.
# 8 - variável->total_vendas: O total de vendas é R$ ...

# 9 - Se o total de vendas for um número negativo (total de vendas < 0).
# Escreva: Erro! O Total de vendas do vendedor não pode ser um número negativo!

# 10 - Se o total de vendas for menor ou igual a R$100,00.
# porcentagem será igual a 0%!
# 11 - Se o total de vendas for maior que R$100,00 até R$350,00.
# porcentagem será igual a 5%!
# 12 - Se o total de vendas for maior que R$350,00.
# porcentagem será igual a 10%!

# 13 - Calculo da comissão: -> comissao é igual ao total de Vendas vezes a
# porcentagem.

# 14 - Escreva: O código do Vendedor é: ...
# 15 - Escreva: A comissão do Vendedor é R$...

while True:
    codigo_input = input("Digite o código do vendedor: ")

    if not codigo_input.isdigit() or len(codigo_input) != 4:
        print("Erro! O código do vendedor tem que ter 4 dígitos!")
        continue
    codigo = int(codigo_input)
    if codigo <= 0:
        print("Erro! O código do vendedor não pode ser um número negativo!")
    elif codigo < 2000 and codigo > 3999:
        print("Erro! O código do vendedor deve estar entre 2000 e 4000!")
    else:
        print("O código do vendedor foi aceito com sucesso!")
        break
total_vendas = 0.0 # Iniciamos a variável total_vendas para evitar NameError.
while True:
    try:
        total_vendas_input = input("Qual é o total de vendas do vendedor: ")
        total_vendas = float(total_vendas_input)
        if total_vendas < 0:
            print("O total de vendas do vendedor não pode ser um número negativo!")
            continue
        break
    except ValueError:
        print("Erro! Digite um valor válido para o total de vendas!")

if total_vendas <= 100:
    porcentagem = 0.0
