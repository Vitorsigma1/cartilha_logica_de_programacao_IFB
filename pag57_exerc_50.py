# Faça um algoritmo que receba a matrícula e duas notas do aluno. Calcular a
# média e mostrar a matrícula do aluno com as seguintes mensagens de acordo com
# os dados a seguir:

# |    Média    |        Mensagem        |
# | Média > 7,0 |    "Aluno Aprovado"    |
# | Média = 7,0 | "Aluno em Recuperação" |
# | Média < 7,0 |    "Aluno Reprovado"   |

numero_matricula = str(input("Digite o número da matrícula do aluno: "))

if not len(numero_matricula) <= 6: # 'Se não'(if not), achei ótimo! - o 'len'
    # força o número editado como 'string' a ter menos ou igual à seis digitos!
    print(f"Erro! O número da matrícula deve ter apenas 6 digitos!")

else:
    while True:
        primeira_nota = float(input("Digite a primeira nota do aluno: "))
        if primeira_nota > 0 and primeira_nota < 10:
            break #Sai do loop da primeira nota quando ela for inválida!
        print(f"Erro! A nota do Aluno vai de 0 até 10!!!")
            
    while True:
        segunda_nota = float(input("Digite a segunda nota do aluno: "))
        if segunda_nota > 0 and segunda_nota < 10:
            break #Sai do loop da segunda nota quando ela for inválida!
        print(f"Erro! A nota do Aluno vai de 0 até 10!!!")
                
    media_notas = (primeira_nota + segunda_nota) / 2
    print(f"\nNúmero da matricula do Aluno: {numero_matricula}")

    if media_notas > 7.0:
        print(f"A média das notas foi {media_notas}, o aluno está Aprovado!")

    elif media_notas == 7.0:
        print(f"A média das notas foi {media_notas}, o aluno está em Recuperação!")

    else:
        print(f"A média das notas foi {media_notas}, o aluno está Reprovado!")

    

