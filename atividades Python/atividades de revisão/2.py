'''2. Sistema de Controle de Notas com Estatísticas
Crie um programa que receba indefinidamente nomes de alunos e suas respectivas notas (0 a 10). O programa deve parar quando o usuário digitar "fim" no nome. Utilize um dicionário para manter os dados.
Ao final, mostre:

A quantidade de alunos cadastrados
A maior e menor nota
A média geral da turma
O nome e a média dos alunos que ficaram acima da média
Uma lista ordenada dos alunos por nota (da maior para a menor).'''


alunos = {}

while True:
    nome = input("Nome (ou 'fim' para parar): ")
    if nome == "fim":
        break
    nota = float(input("Nota (0 a 10): "))
    if nota < 0 or nota > 10:
        print("Nota inválida")
        continue
    alunos[nome] = nota

if len(alunos) > 0:
    quantidade = len(alunos)
    maior = max(alunos.values())
    menor = min(alunos.values())
    media = sum(alunos.values()) / quantidade

    print("Alunos cadastrados:", quantidade)
    print("Maior nota:", maior)
    print("Menor nota:", menor)
    print(f"Média da turma: {media:.2f}")

    print("Acima da média:")
    for nome, nota in alunos.items():
        if nota > media:
            print(nome, nota)

    print("Ranking:")
    ranking = sorted(alunos.items(), key=lambda item: item[1], reverse=True)
    for nome, nota in ranking:
        print(nome, nota)
else:
    print("Nenhum aluno cadastrado")