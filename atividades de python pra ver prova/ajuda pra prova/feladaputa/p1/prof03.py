# solucao para questao 3 - palindromos

texto = input("Digite uma palavra ou frase: ")

# Remove espaços e coloca tudo em minúsculo
texto_limpo = texto.replace(" ", "").lower()

# obtem texto invertido pelo metodo slice (fatiamento)
invertido = texto_limpo[::-1]

'''
#
# outras formas de inverter string
#

# loop
invertido = ""
for c in texto:
    invertido = c + invertido

# loop com indice
invertido = ""
for i in range(len(texto) - 1, -1, -1):
    invertido += texto[i]

'''

# Verifica se é igual ao inverso
if texto_limpo == invertido :
    print("É um palíndromo")
else:
    print("Não é um palíndromo")
    