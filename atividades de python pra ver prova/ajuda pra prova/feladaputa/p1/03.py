'''
Elabore  um  programa  em  Python que verifique se uma palavra ou frase informada pelo 
usuário é um palíndromo. 
 
Requisitos do programa: 
 
●  O programa deve solicitar ao usuário a entrada de uma string (palavra ou frase). 
●  O  programa  deve  ignorar  diferenças  entre  letras  maiúsculas  e  minúsculas,  bem 
como espaços em branco; 
●  Após o processamento, o programa deve informar: 
○  "É um palíndromo" ou 
○  "Não é um palíndromo" 
'''
lista1 = []

lista2 = []

palavra = (input('Escreva um palídromo: '))

lista1.append(palavra)

lista2.append(palavra)

lista2.reverse()

if lista1 == lista2:
    print('É um palíndromo')
    
else:
    print('Não é um palíndromo')