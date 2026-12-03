'''3.Controle de Estoque com Ações Dinâmicas
Crie um programa com um dicionário representando o estoque:

estoque = {
    "lapis": 10,
    "caneta": 5,
    "borracha": 8
}

O usuário pode escolher as seguintes ações:

Adicionar item
Remover item do estoque
Listar itens
Consultar item específico
Sair

Regras:

Não permitir valores negativos.
Ao consultar, avisar se o item não existe.
Ao digitar uma ação inválida, mostrar mensagem de erro.'''


estoque = {
    "lapis": 10,
    "caneta": 5,
    "borracha": 8
}

while True:
    print("\n1 - Adicionar item")
    print("2 - Remover item")
    print("3 - Listar itens")
    print("4 - Consultar item")
    print("5 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        item = input("Item: ")
        qtd = int(input("Quantidade: "))
        if qtd <= 0:
            print("Quantidade inválida")
        elif item in estoque:
            estoque[item] += qtd
        else:
            estoque[item] = qtd

    elif opcao == "2":
        item = input("Item: ")
        if item not in estoque:
            print("Item não existe")
        else:
            qtd = int(input("Quantidade a remover: "))
            if qtd <= 0:
                print("Quantidade inválida")
            elif qtd > estoque[item]:
                print("Estoque insuficiente")
            else:
                estoque[item] -= qtd

    elif opcao == "3":
        for item, qtd in estoque.items():
            print(item, qtd)

    elif opcao == "4":
        item = input("Item: ")
        if item in estoque:
            print(item, estoque[item])
        else:
            print("Item não existe")

    elif opcao == "5":
        break

    else:
        print("Ação inválida")