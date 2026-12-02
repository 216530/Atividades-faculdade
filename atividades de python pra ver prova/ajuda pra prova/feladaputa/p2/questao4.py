'''
Figurinhas da Copa do Mundo
'''

figurinhas = {
}


contagem = {
}
while True:
    # Exibição do Menu
    print("--- Menus das Figurinhas ---")
    print("1.Cadastrar figurinha")
    print("2.Listar figurinhas")
    print("3.Exibir relatório")
    print("4.Sair")
    
    op = input('Escolha uma opção: ')
    
    if op == '1':
        nome = input("\nEscreva o nome do jogador: ").lower()
        selecao = input("\nEscreva a seleção a qual o jogador pertence: ").lower()
        posicao = input("\nEscreva a posição do jogador: ").lower()
        raridade = input("\nEscreva a raridade da figurinha: ").lower()
        
        figurinhas['nome'] = nome
        figurinhas['selecao'] = selecao
        figurinhas['posicao'] = posicao
        figurinhas['raridade'] = raridade
        
        contagem[selecao] = contagem.get(selecao, 0) + 1
        
    if op == '2':
        for n in figurinhas.items():
            print(f'{n}')
    
    if op == '3':
        for selecao, quantidade in contagem.items():
            print(f'{selecao}: {quantidade} figurinhas')
    
    
    
    
    elif op == '4':
        print('Finalizando...')
        break
    

        
















