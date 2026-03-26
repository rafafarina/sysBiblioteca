#importando as classes dos arquivos
from Usuarios import Usuario
from Livros import Livro
from Gerenciadores import Gerenciador

# Criando instâncias de livros
livro1 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1)
livro2 = Livro("Harry Potter 1", "J.K. Rowling", 1)

# Criando instâncias de usuários
usuario1 = Usuario("Rafael", [])
usuario2 = Usuario("Maria", [])

# Criando instância do gerenciador
gerenciador = Gerenciador()

# Adicionando livros e usuários ao gerenciador
gerenciador.adicionarProduto(livro1)
gerenciador.adicionarProduto(livro2)
gerenciador.adicionarUsuario(usuario1)
gerenciador.adicionarUsuario(usuario2)

#Menu de opções
while True:
    print("\n -=Bem vindo á biblioteca Farina! Escolha uma opção para continuar=-")
    print("\n 1. Adicionar livro")
    print("\n 2. Adicionar usuário")
    print("\n 3. Mostrar informações")
    print("\n 4. Emprestar livro")
    print("\n 5. Devolver livro")
    print("\n 6. Sair")
    print("\n ---------------------------------------------")
    opcao = input("\n Digite o número da opção desejada: ")
    if opcao == "1":
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor do livro: ")
        status = input("Digite o status do livro (1 para disponível, 0 para indisponível): ")
        novoLivro = Livro(titulo, autor, status)
        gerenciador.adicionarProduto(novoLivro)
        print(f"Livro '{titulo}' adicionado com sucesso!")
    elif opcao == "2":
        nome = input("Digite o nome do usuário: ")
        novoUsuario = Usuario(nome, [])
        gerenciador.adicionarUsuario(novoUsuario)
        print(f"Usuário '{nome}' adicionado com sucesso!")
    elif opcao == "3":
        while True:
            print("\n Qual informação você deseja visualizar?")
            print("\n 1. Livros disponíveis")
            print("\n 2. Usuários cadastrados")
            print("\n 3. Informações dos livros")
            print("\n 4. Informações gerais do gerenciador")
            print("\n 5. Voltar ao menu principal")
            opcaoInfo = input("\n Digite o número da opção desejada: ")
            if opcaoInfo == "1":
                livrosDisponiveis = [Livro for Livro in gerenciador.listarProdutos() if Livro.status == 1]
                if livrosDisponiveis:
                    print("\n Livros disponíveis:")
                    for Livro in livrosDisponiveis:
                        print(f"- {Livro.titulo} por {Livro.autor}")
                else:
                    print("\n Não há livros disponíveis no momento.")
            elif opcaoInfo == "2":
                usuariosCadastrados = gerenciador.listarUsuarios()
                if usuariosCadastrados:
                    print("\n Usuários cadastrados:")
                    for Usuario in usuariosCadastrados:
                        print(f"- {Usuario.nome}")
                else:
                    print("\n Não há usuários cadastrados no momento.")
            elif opcaoInfo == "3":
                livros = gerenciador.listarProdutos()
                if livros:
                    print("\n Informações dos livros:")
                    for livros in livros:
                        livros.exibirInformacoes()
                        print("---------------------------------")
                else:
                    print("\n Não há livros cadastrados no momento.")
            elif opcaoInfo == "4":
                gerenciador.mostrarInformacoes()
            elif opcaoInfo == "5":
                break
            else:
                print("Opção inválida. Por favor, tente novamente.")
    elif opcao == "4":
        nomeUsuario = input("Digite o nome do usuário que deseja emprestar um livro: ")
        tituloLivro = input("Digite o título do livro que deseja emprestar: ")
        usuarioEncontrado = None
        livroEncontrado = None
        for usuario in gerenciador.listarUsuarios():
            if usuario.nome == nomeUsuario:
                usuarioEncontrado = usuario
                break
        for livro in gerenciador.listarProdutos():
            if livro.titulo == tituloLivro:
                livroEncontrado = livro
                break
        if usuarioEncontrado and livroEncontrado:
            usuarioEncontrado.emprestarLivro(livroEncontrado)
        elif usuarioEncontrado and not livroEncontrado:
            print(f"Livro '{tituloLivro}' não encontrado.")
        elif not usuarioEncontrado and livroEncontrado:
            print(f"Usuário '{nomeUsuario}' não encontrado.")
        else:
            print(f"Usuário '{nomeUsuario}' e livro '{tituloLivro}' não encontrados.")
    elif opcao == "5":
        nomeUsuario = input("Digite o nome do usuário que deseja devolver um livro: ")
        tituloLivro = input("Digite o título do livro que deseja devolver: ")
        usuarioEncontrado = None
        livroEncontrado = None
        for usuario in gerenciador.listarUsuarios():
            if usuario.nome == nomeUsuario:
                usuarioEncontrado = usuario
                break
        for livro in gerenciador.listarProdutos():
            if livro.titulo == tituloLivro:
                livroEncontrado = livro
                break
        if usuarioEncontrado and livroEncontrado:
            usuarioEncontrado.devolverLivro(livroEncontrado)
        elif usuarioEncontrado and not livroEncontrado:
            print(f"Livro '{tituloLivro}' não encontrado.")
        elif not usuarioEncontrado and livroEncontrado:
            print(f"Usuário '{nomeUsuario}' não encontrado.")
        else:
            print(f"Usuário '{nomeUsuario}' e livro '{tituloLivro}' não encontrados.")
    elif opcao == "6":
        print("Saindo do sistema. Até mais!")
        break
            