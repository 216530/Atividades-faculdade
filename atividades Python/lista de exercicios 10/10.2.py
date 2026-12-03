'''2. Jogo da Forca

Desenvolva uma aplicação que implemente o Jogo da Forca e que, a 
cada execução, escolha uma palavra aleatória de uma lista de palavras. O jogador poderá errar 5 vezes antes de ser "enforcado". 
A lista de palavras pode ser obtida de um arquivo ou Hard-coded. Abaixo, é sugerida uma interface no console para interação com o programa. 

Digite uma letra: A
-> Você errou pela 1ª vez. Tente de novo!

Digite uma letra: O
A palavra é: _ _ _ _ O

Digite uma letra: E
A palavra é: _ E _ _ O

Digite uma letra: S
-> Você errou pela 2ª vez. Tente de novo!
'''



import random

palavras = ["python", "banco", "dados", "sistema", "rede", "teclado", "monitor",
            "programa", "internet", "algoritmo", "variavel", "funcao", "servidor"]

palavra = random.choice(palavras)
acertadas = []
erradas = []
max_erros = 5

desenhos = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    ========="""
]

print("=== JOGO DA FORCA ===")

while True:
    print(desenhos[len(erradas)])

    mostrar = ""
    for letra in palavra:
        if letra in acertadas:
            mostrar += letra + " "
        else:
            mostrar += "_ "
    print("\nPalavra:", mostrar)
    print("Letras erradas:", ", ".join(erradas))
    print("Erros:", len(erradas), "de", max_erros)

    if "_" not in mostrar:
        print("\nParabens! Voce ganhou! A palavra era", palavra)
        break

    if len(erradas) == max_erros:
        print("\nVoce foi enforcado! A palavra era", palavra)
        break

    letra = input("\nDigite uma letra: ").lower().strip()

    if len(letra) != 1 or not letra.isalpha():
        print("Digite apenas uma letra!")
        continue

    if letra in acertadas or letra in erradas:
        print("Voce ja tentou essa letra!")
        continue

    if letra in palavra:
        acertadas.append(letra)
        print("Acertou!")
    else:
        erradas.append(letra)
        print("Errou!")
