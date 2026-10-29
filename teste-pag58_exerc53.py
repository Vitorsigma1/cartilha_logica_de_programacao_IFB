# 1. Validação do Código do Vendedor
while True:
    codigo_input = input("Digite o código do vendedor (4 dígitos): ")
    
    if not codigo_input.isdigit() or len(codigo_input) != 4:
        print("Erro! O código do vendedor deve ter exatamente 4 dígitos numéricos!")
        continue  
        
    codigo = int(codigo_input)
    
    if codigo <= 0:
        print("Erro! O código do vendedor não pode ser menor ou igual a zero!")
    elif codigo < 1000 or codigo > 1999:
        print("Erro! O código do vendedor deve estar entre 1000 e 1999!")
    else:
        break

# 2. Validação do Valor de Vendas
valor_vendas = 0.0  # Inicializamos a variável aqui para evitar o NameError

while True:
    try:
        entrada_vendas = input("Digite o valor total de vendas: R$").replace(",", ".")
        valor_vendas = float(entrada_vendas)
        
        if valor_vendas < 0:
            print("Erro! O valor das vendas não pode ser negativo.")
            continue
        break
    except ValueError:
        print("Erro! Digite um valor numérico válido para as vendas.")

# 3. Lógica da Comissão
if valor_vendas <= 100:
    percentagem = 0
elif valor_vendas <= 350:
    percentagem = 0.05
else:
    percentagem = 0.10

comissao = valor_vendas * percentagem

print("\n--- Resumo ---")
print(f"O código do vendedor é: {codigo:04d}")
print(f"O valor da comissão do vendedor é: R${comissao:.2f}")
