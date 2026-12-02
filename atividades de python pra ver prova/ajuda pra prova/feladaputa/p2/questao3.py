'''
Controle de Vendas
'''

ingressos = {
}

selecao = {
}

while True:
    # Exibição do Menu
    print("--- Compra de Ingressos ---")
    print("\n--- Escolha a categoria ---")
    print("inferiores")
    print("superiores")
    print("centrais")
    print("setores")
    
    opc = input('Escolha continuar(1) ou sair(2): ')
    
    if opc == '1':
        categoria = input("\nEscreva a categoria(como está no menu): ").lower()
        qtd = int(input("\nQuantidade: "))
        ingressos[categoria] = ingressos.get(categoria, 0) + qtd
        
        pais = input("\nEscreva a seleção que você torce: ").lower()
        selecao[pais] = selecao.get(pais, 0) + qtd
        print("Seleção adicionada!")
        
    else:
        total = sum(ingressos.values())
        maior = max(ingressos.values())
        print('A maior quantia de ingressos foi: ', maior)

        for c, q in ingressos.items():
            print(f"\nCategoria e quantidade: \n{c}: {q}")
        
        maior_torcida = sum(selecao.values())
        
        print(f'O maior númeor de torcedores foi {maior_torcida}')
        
        
        
        break
    
    
    

        















