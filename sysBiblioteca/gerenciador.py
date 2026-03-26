class Gerenciador:
    #getters e setters
    def __init__(self):
        self.usuarios = []
        self.produtos = []
    
    def mostrarInformacoes(self):
        print("Gerenciador de Biblioteca")
        print(f"Total de usuários: {len(self.usuarios)}")
        print(f"Total de produtos: {len(self.produtos)}")

    #Metodos da classe Gerenciador
    def adicionarUsuario(self, usuario):
        self.usuarios.append(usuario)

    def adicionarProduto(self, produto):
        self.produtos.append(produto)

    def listarUsuarios(self):
        return self.usuarios

    def listarProdutos(self):
        return self.produtos
