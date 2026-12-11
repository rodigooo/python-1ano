lista_de_compras = set()
while True:
    print("\n\nBem-vindo à lista de compras\n",
          "Opções:\n",
          "\tEscrever item: Adicionar à lista\n",
          "\tVer: Ver os itens na lista\n",
          "\tRemover: Remover um item da lista\n",
          "\tSair: Sair do programa\n")
    escolha = input("Escolha a opção: ").strip().lower()
    match escolha:
        case "ver":
            if lista_de_compras:
                for index, item in enumerate(lista_de_compras, 1):
                    print(f"{index} -> {item}")
                input("Enter para continuar")
            else:
                print("Lista vazia")
        case "remover":
            try:
                lista_de_compras.remove(
                    input("Que item deseja remover? ")
                )
                print("Feito!")
            except KeyError:
                print("Esse item não está na lista!")
        case "sair":
            quit(0)
        case _:
            lista_de_compras.add(escolha)
            print("Feito!")