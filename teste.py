import view, model

model.setup()

while True:

    print("Bem-vindo à Biblioteca!")
    print("-----------------------")
    print("1 - Cadastrar livro\n" 
        "2 - Listar livros\n"
        "3 - Deletar livro\n"
        "4 - Atualizar livro\n"
        "0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    match opcao:
        case 0:
            print("Saindo...")
            break
        case 1:
            view.mostrar_cadastrar_livro()
        case 2:
            view.listar_livros()
        case 3:
            view.deletar_livro()
        case 4:
            view.atualizar_livro()
        case _:
            print("Opção inválida, tente novamente.")