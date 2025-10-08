import controller

def mostrar_cadastrar_livro():

    print("Cadastro de livros:")
    print("-------------------")

    nome = input("Nome: ")
    autor = input("Autor: ")

    controller.cadastrar_livro(nome, autor)

def listar_livros():

    print("Listagem de livros:")
    print("-------------------")
    # Recebe a lista de tuplas (nome, autor) referente aos livros cadastrados
    livros = controller.Listagem_de_livros()
    if not livros:
        print("Nenhum livro cadastrado.")
        return
    else:
        for livro in livros:
            print(f"Nome: {livro[0]} \t Autor: {livro[1]}\n")

def deletar_livro():
    print("Deletar livro:")
    print("--------------")

    nome = input("Nome do livro: \n")

    controller.deletar_livro(nome)

def atualizar_livro():
    print("Atualizar livro:")
    print("----------------")

    nome = input("Nome do livro a ser atualizado: \n")
    novo_nome = input("Novo nome: \n")
    novo_autor = input("Novo autor: \n")

    controller.atualizar_livro(nome, novo_nome, novo_autor)