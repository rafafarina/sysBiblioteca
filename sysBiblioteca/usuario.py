from livro import Livro
class Usuario:
    #getters e setters
    def __init__(self, nome, listLivros):
        self.nome = nome
        self.listLivros = listLivros

    def mostrarInformacoes  (self):
        print(f"Nome: {self.nome}")
        if self.listLivros == []:
            print("Livros prestados: Nenhum")
        else:
            print("Livros prestados:")
            for livro in self.listLivros:
                print(f"- {livro}")
    
    #Metodos da classe Usuario
    def emprestarLivro(self, livro):
        if livro.status == 1:
            self.listLivros.append(livro)
            livro.emprestar()
        else:
            print(f"O livro '{livro.titulo}' não está disponível para empréstimo.")
    
    def devolverLivro(self, livro):
        if livro in self.listLivros:
            self.listLivros.remove(livro)
            livro.devolver()
        else:
            print(f"O usuário '{self.nome}' não tem o livro '{livro.titulo}' emprestado.")
    
    def consultarLivrosEmprestados(self):
        if self.listLivros:
            print(f"Livros prestados por {self.nome}:")
            for livro in self.listLivros:
                print(f"- {livro}")
        else:
            print(f"O usuário '{self.nome}' não tem livros emprestados.")
    

# exemplo de uso
#usuario1 = Usuario("Juan", ["O Senhor dos Anéis", "Harry Potter"])