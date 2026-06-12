# Cadastro de Produtos
# Sistema simples de CRUD usando uma lista para armazenar os produtos

produtos = []
proximo_id = 1


def cadastrar_produto():
    global proximo_id

    print("\n--- CADASTRAR NOVO PRODUTO ---")
    descricao = input("DESCRIÇÃO: ")
    valor = float(input("VALOR: "))
    quantidade = int(input("QUANTIDADE: "))
    validade = input("VALIDADE (dd/mm/aaaa): ")

    produto = {
        "id": proximo_id,
        "descricao": descricao,
        "valor": valor,
        "quantidade": quantidade,
        "validade": validade
    }

    produtos.append(produto)
    proximo_id += 1

    print(f"PRODUTO CADASTRADO COM SUCESSO! ID: {produto['id']}")


def listar_produtos():
    print("\n--- LISTA DE PRODUTOS ---")

    if len(produtos) == 0:
        print("NENHUM PRODUTO CADASTRADO AINDA.")
        return

    for produto in produtos:
        print(f"ID: {produto['id']}")
        print(f"DESCRIÇÃO: {produto['descricao'].upper()}")
        print(f"VALOR: R$ {produto['valor']:.2f}")
        print(f"QUANTIDADE: {produto['quantidade']}")
        print(f"VALIDADE: {produto['validade']}")
        print("-" * 30)


def buscar_produto(id_produto):
    for produto in produtos:
        if produto["id"] == id_produto:
            return produto
    return None


def atualizar_produto():
    print("\n--- ATUALIZAR PRODUTO ---")
    id_produto = int(input("DIGITE O ID DO PRODUTO QUE DESEJA ATUALIZAR: "))

    produto = buscar_produto(id_produto)

    if produto is None:
        print("PRODUTO NÃO ENCONTRADO.")
        return

    print("DEIXE EM BRANCO PARA MANTER O VALOR ATUAL.")

    nova_descricao = input(f"DESCRIÇÃO ({produto['descricao']}): ")
    if nova_descricao != "":
        produto["descricao"] = nova_descricao

    novo_valor = input(f"VALOR ({produto['valor']}): ")
    if novo_valor != "":
        produto["valor"] = float(novo_valor)

    nova_quantidade = input(f"QUANTIDADE ({produto['quantidade']}): ")
    if nova_quantidade != "":
        produto["quantidade"] = int(nova_quantidade)

    nova_validade = input(f"VALIDADE ({produto['validade']}): ")
    if nova_validade != "":
        produto["validade"] = nova_validade

    print("PRODUTO ATUALIZADO COM SUCESSO!")


def excluir_produto():
    print("\n--- EXCLUIR PRODUTO ---")
    id_produto = int(input("DIGITE O ID DO PRODUTO QUE DESEJA EXCLUIR: "))

    produto = buscar_produto(id_produto)

    if produto is None:
        print("PRODUTO NÃO ENCONTRADO.")
        return

    produtos.remove(produto)
    print("PRODUTO EXCLUÍDO COM SUCESSO!")


def menu():
    while True:
        print("\n========== MENU ==========")
        print("1 - CADASTRAR PRODUTO")
        print("2 - LISTAR PRODUTOS")
        print("3 - ATUALIZAR PRODUTO")
        print("4 - EXCLUIR PRODUTO")
        print("5 - SAIR")

        opcao = input("ESCOLHA UMA OPÇÃO: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            atualizar_produto()
        elif opcao == "4":
            excluir_produto()
        elif opcao == "5":
            print("SAINDO DO SISTEMA...")
            break
        else:
            print("OPÇÃO INVÁLIDA, TENTE NOVAMENTE.")


menu()