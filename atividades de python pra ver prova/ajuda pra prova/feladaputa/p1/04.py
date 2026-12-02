'''
a)  Crie uma lista vazia chamada notas. 
b)  Solicite ao usuário a entrada de notas (valores numéricos), armazenando-os na lista. 
c)  A leitura de valores irá prosseguir até que uma condição de parada seja informada 
 
Após o preenchimento da lista, o programa deve: 
 
●  Exibir todas as notas armazenadas; 
●  Calcular e exibir a média das notas; 
●  Exibir a maior e a menor nota; 
 
Em seguida: 
●  Solicite ao usuário uma nova nota e adicione à lista 
●  Solicite ao usuário uma nota a ser removida e remova a primeira ocorrência dessa 
nota na lista (caso exista); 
●  Por fim, exiba a lista atualizada. 
'''

# variáveis

notas = []

while True:
    digito = float((input('Digite as notas(000 para parar): ')))
    notas.append(digito)
    if digito == 000:
        notas.remove(000)
        break

maior = max(notas)

menor = min(notas)

media = sum(notas) / len(notas)

print(f'A média das notas {notas} é: {media}, sendo a maior {maior} e a menor {menor}')


notaAdd = float(input('Adicione outra nota: '))

notas.append(notaAdd)

notaRem = float(input('Digite uma nota para ser removida: '))

if notaRem in notas:
    notas.remove(notaRem)

print('A nova lista de notas ficou: ', notas)





















