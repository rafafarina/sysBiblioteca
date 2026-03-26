class Livro:
    #getters e setters
    def __init__(self, titulo, autor, status):
        self.titulo = titulo
        self.autor = autor
        self.status = bool(status)

    def exibirInformacoes(self):
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        if self.status == 1:
            print("Status: Disponível")
        else:            
            print("Status: Indisponível")
    
    #Metodos da classe Livro
    def emprestar(self):
        if self.status == 1:
            self.status = 0
            print(f"O livro '{self.titulo}' foi emprestado.")
        else:
            print(f"O livro '{self.titulo}' não está disponível para empréstimo.")
    
    def devolver(self):
        if self.status == 0:
            self.status = 1
            print(f"O livro '{self.titulo}' foi devolvido.")
        else:
            print(f"O livro '{self.titulo}' já está disponível na biblioteca.")
    
    def consultarStatus(self):
        if self.status == 1:
            print(f"O livro '{self.titulo}' está disponível.")
        else:
            print(f"O livro '{self.titulo}' está indisponível.")
    

