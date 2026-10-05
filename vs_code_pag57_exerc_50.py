# Faça um algoritmo que receba a matrícula e duas notas do aluno. Calcular a média e mostrar a matrícula
# do aluno com as seguintes mensagens de acordo com os dados a seguir:

# |    Média    |         Mesagem        |
# | Média > 7,0 |    "Aluno Aprovado"    |
# | Média = 7,0 | "Aluno em Recuperação" |
# | Média < 7,0 |    "Aluno Reprovado"   |

matricula_aluno = str(input("Digite o número da matrícula do aluno: "))# A variável recebe o número da matrícula.

if not len(matricula_aluno) <= 6:# Se não for menor ou igual a seis digitos. (len - leitura dos digitos)
    print("Erro! A matricula do aluno tem apenas 6 digitos!")# Imprime mensagem de erro!

else:
    while True:# Enquanto for verdadeiro.    
        primeira_nota = float(input("Digite a primeira nota do aluno: "))# A variável recebe a primeira nota.
        if primeira_nota > 0 and primeira_nota < 10:# Se verdadeiro, a variável ficar entre 0 e 10!
            break# Senão for verdadeiro.
        print("Erro! - A nota do aluno vai de 0 até 10!")# Senão imprime mensagem de erro!
        
    while True:
        segunda_nota = float(input("Digite a segunda nota do aluno: "))
        if segunda_nota > 0 and segunda_nota < 10:
            break
        print("Erro! - A nota do aluno vai de 0 até 10!")

media_aluno = (primeira_nota + segunda_nota) / 2 # Processamento das médias das notas do aluno.

if media_aluno > 7.0:# Se a variável for maior que 7, imprimir mensagem.
    print("A nota do Aluno é:", "{}".format(media_aluno), "o Aluno está Aprovado!")
elif media_aluno == 7.0:# Se a variável for igual a 7, imprimir mensagem.
    print("A nota do Aluno é:", "{}".format(media_aluno), "o Aluno está de Recuperação!")
else:# Senão, imprimir mensagem abaixo.
    print("A nota do Aluno é:", "{}".format(media_aluno), "o Aluno está Reprovado!")
    
