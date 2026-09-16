# Faça um algoritmo que receba nome, turma e três notas do aluno. Calcule a
# média ponderada considerando: primeira nota peso um, segunda nota peso dois
# e terceira nota peso três, informar o nome, a turma e a média do aluno que a
# média for inferior a sete.

nome_aluno = str(input("Digite o nome do aluno: "))
turma_aluno = str(input("Digite a turma do aluno: "))
nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))
nota_3 = float(input("Digite a terceira nota: "))

media_ponderada = (nota_1 * 1) + (nota_2 * 2) + (nota_3 * 3) / 6

if media_ponderada <= 7:
    print(f"O aluno {nome_aluno}, é da turma: {turma_aluno}")
    print(f"O aluno não foi aprovado sua nota é: {media_ponderada}")
else:
    print(f"O aluno foi aprovado com nota: {media_ponderada}")

