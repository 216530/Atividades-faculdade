
# solucao para questao 4 com listas

notas = []

# Entrada de dados
while True:
    entrada = input("Digite uma nota (ou 'fim' para encerrar): ")
    
    if entrada.lower() == 'fim':
        break
    
    nota = float(entrada)
    notas.append(nota)

if len(notas) == 0:
    print("Nenhuma nota informada")
    exit(0)

# Exibir todas as notas armazenadas
print("\nNotas:", notas)

# media, maior e menor nota
if len(notas) > 0:
    media = sum(notas) / len(notas)
    print(f"Média: {media:.2f}")
    print(f"Maior nota: {max(notas)}")
    print(f"Menor nota: {min(notas)}")
else:
    print("Nenhuma nota informada.")

# Adicionar nova nota
try:
    nova_nota = float(input("\nDigite uma nova nota para adicionar: "))
    notas.append(nova_nota)
except ValueError:
    print("Nota inválida.")

# Remover nota
try:
    remover = float(input("Digite uma nota para remover: "))
    if remover in notas:
        notas.remove(remover)
        print("Nota removida com sucesso.")
    else:
        print("Nota não encontrada.")
except ValueError:
    print("Valor inválido.")

# Lista final
print("Lista atualizada:", notas)