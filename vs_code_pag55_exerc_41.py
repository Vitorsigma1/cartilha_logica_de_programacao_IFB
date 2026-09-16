# Faça um algoritmo que receba um nome, turma e três notas do aluno. Calcule a média ponderada 
# considerando: primeira nota peso um, segunda nota peso dois, terceira nota peso três, informar o nome,
# a turma e a média do aluno que a média for inferior a sete.

nome_aluno = str(input("Digite o nome do aluno: "))
turma_aluno = str(input("Digite a turma do aluno: "))
nota_1 = float(input("Digite a primeira nota do aluno: "))
nota_2 = float(input("Digite a segunda nota do aluno: "))
nota_3 = float(input("Digite a terceira nota do aluno: "))
media_ponderada = (nota_1 * 1) + (nota_2 * 2) + (nota_3 * 3) / 6

if media_ponderada <= 7:
    print("O nome do aluno é:", "{}".format(nome_aluno), "da turma:", "{}".format(turma_aluno))
    print("O aluno não foi aprovado, sua nota é:", "{}".format(media_ponderada))
else:
    print("O aluno", "{}".format(nome_aluno), "foi aprovado com nota", "{:.2f}".format(media_ponderada))
