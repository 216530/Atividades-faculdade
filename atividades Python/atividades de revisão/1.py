'''1.Lista de palavras
Desenvolva uma aplicação que lê palavras, armazenando-as em uma lista até que uma condição de parada seja informada. A seguir a aplicação deverá exibir a lista ordenada em ordem crescente pelo tamanho das palavras.
Revisão: Strings, manipulação de listas'''


palavras = []

while True:
    palavra = input("Palavra (ou 'fim' para parar): ")
    if palavra == "fim":
        break
    palavras.append(palavra)

palavras.sort(key=len)

for p in palavras:
    print(p)