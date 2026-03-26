class Gerenciador:
    #getters e setters
    def __init__(self):
        self.usuarios = []
        self.livros = []
    
    def mostrarInformacoes(self):
        print("Gerenciador de Biblioteca")
        print(f"Total de usuários: {len(self.usuarios)}")
        print(f"Total de livros: {len(self.livros)}")

    #Metodos da classe Gerenciador
    def adicionarUsuario(self, usuario):
        self.usuarios.append(usuario)

    def adicionarLivro(self, livro):
        self.livros.append(livro)

    def listarUsuarios(self):
        return self.usuarios

    def listarLivros(self):
        return self.livros
