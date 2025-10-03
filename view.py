import controller

def mostrar_cadastrar_livro():

    print("Cadastro de livros:")
    print("-------------------")

    nome = input("Nome:")
    autor = input("Autor:")

    controller.cadastrar_livro(nome, autor)

def listar_livros():

    print("Listagem de livros:")
    print("-------------------")
    # Recebe a lista de tuplas (nome, autor) referente aos livros cadastrados
    livros = controller.Listagem_de_livros()

    for livro in livros:
        print(f"Nome: {livro[0]} \t Autor: {livro[1]}")

def deletar_livro():
    print("Deletar livro:")
    print("--------------")

    nome = input("Nome do livro")