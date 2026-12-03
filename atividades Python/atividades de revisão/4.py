'''4. Jogo de Adivinhação com Histórico
Crie um jogo onde o computador escolhe um número aleatório entre 1 e 100. O jogador tenta adivinhar, e o programa deve dizer:

"Maior" se o número correto é maior.
"Menor" se o número correto é menor.

O programa deve armazenar em uma lista:

Cada tentativa
A dica dada
Se foi mais próximo ou mais distante que a tentativa anterior

Ao final, mostrar um resumo mostrando cada jogada realizada e o número de tentativas.
Revisão: loops, condições, listas, random, lógica de comparação.

essa e a revisao q ele passou'''



import random

numero = random.randint(1, 100)
historico = []
anterior = None

while True:
    palpite = int(input("Palpite (1 a 100): "))

    if palpite == numero:
        dica = "Acertou"
    elif numero > palpite:
        dica = "Maior"
    else:
        dica = "Menor"

    if anterior is None:
        proximidade = "Primeira tentativa"
    elif abs(numero - palpite) < abs(numero - anterior):
        proximidade = "Mais próximo"
    elif abs(numero - palpite) > abs(numero - anterior):
        proximidade = "Mais distante"
    else:
        proximidade = "Mesma distância"

    historico.append((palpite, dica, proximidade))
    print(dica)

    if palpite == numero:
        break

    anterior = palpite

print("\nResumo")
for i, (palpite, dica, proximidade) in enumerate(historico, start=1):
    print(f"{i}ª jogada: {palpite} | {dica} | {proximidade}")
print("Total de tentativas:", len(historico))