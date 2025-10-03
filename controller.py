import model

def cadastrar_livro(nome, autor):

    model.cadastrar_livro(nome, autor)

def Listagem_de_livros():
    listagem = model.listagem_de_livros()
    return listagem

def deletar_livro(nome):
    model.deletar_livro(nome)