# Faça um algoritmo que receba a matrícula e duas notas do aluno. Calcular a
# média e mostrar a matrícula do aluno com as seguintes mensagens de acordo com
# os dados a seguir:

# |    Média    |        Mensagem        |
# | Média > 7,0 |    "Aluno Aprovado"    |
# | Média = 7,0 | "Aluno em Recuperação" |
# | Média < 7,0 |    "Aluno Reprovado"   |

numero_matricula = str(input("Digite o número da matrícula do aluno: "))
# A variável numero_matricula recebe o número da matrícula do aluno como um
# texto.

while not len(numero_matricula) <= 6: # 'Se não'(if not), achei ótimo! -
# o 'len' força o número editado como 'string' a ter menos ou igual à seis
# digitos!
    print(f"Erro! O número da matrícula deve ter apenas 6 digitos!")
    # Imprima na tela "Erro! O número...
    numero_matricula = str(input("Digite o número da matrícula do aluno: "))
    # A variável numero_matricula recebe um número digitado pelo usuário editado
    # como 'string'.
else: # Então
    while True: # Enquanto for verdadeiro.
        primeira_nota_input = input("Digite a primeira nota do aluno: ").replace(",", ".")
        # A variável primeira_nota recebe o valor da nota como um número decimal,
        # digitado pelo usuário.
        primeira_nota = float(primeira_nota_input)
        # A variável primeira_nota recebe a variável primeira_nota_input
        # convertida para um número decimal.
        
        if primeira_nota > 0 and primeira_nota < 10:
        # Se a variável primeira_nota for maior que zero e também menor que dez.
            break # Sai do loop da primeira nota quando ela for inválida!
        print(f"Erro! A nota do Aluno vai de 0 até 10!!!")
        # Imprima na tela "Erro! A nota do...
            
    while True: # Enquanto for verdadeiro.
        segunda_nota_input = input("Digite a segunda nota do aluno: ").replace(",", ".")
        # A variável segunda_nota recebe o valor da nota como um número decimal,
        # digitado pelo usuário.
        segunda_nota = float(segunda_nota_input)
        # A variável segunda_nota recebe a variável segunda_nota_input
        # convertida para um número decimal.
        if segunda_nota > 0 and segunda_nota < 10:
        # Se a variável segunda_nota for maior que zero e menor que dez.
            break #Sai do loop da segunda nota quando ela for inválida!
        print(f"Erro! A nota do Aluno vai de 0 até 10!!!")
        # Imprima na tela "Erro! A nota do...
                
    media_notas = (primeira_nota + segunda_nota) / 2
    # A variável media_notas recebe a média, que é a variável primeira_nota mais
    # a variável segunda_nota dividido por dois.
    print(f"\nNúmero da matricula do Aluno: {numero_matricula}")
    # Imprima na tela e pule uma linha "Número da matrícula...

    if media_notas > 7.0: # Se a variável media_notas for maior que 7.0.
        print(f"A média das notas foi {media_notas:.2f}, o aluno está Aprovado!")
        # Imprima na tela "A média das notas...

    elif media_notas == 7.0: # Então se a variável for igual a 7.0.
        print(f"A média das notas foi {media_notas:.2f}, o aluno está em Recuperação!")
        # Imprima na tela "A média das notas...

    else: # Senão
        print(f"A média das notas foi {media_notas:.2f}, o aluno está Reprovado!")
        # Imprima na tela "A média das notas...
    

