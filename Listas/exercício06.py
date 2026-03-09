# Questão 6 
# Implemente em Python uma classe ListaEncadeada. A implementação deve conter:
# ●	Classe Node com campos dado e proximo

class Node:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None

# ●	Referências inicio_lista e fim_lista
class ListaEncadeada:
    def __init__(self):
        self.inicio_lista = None
        self.fim_lista = None

# ●	Métodos: adicionar(dado), remover_inicio(), exibir(), esta_vazia()

    def esta_vazia(self):
        return self.inicio_lista is None

    def adicionar(self, dado):
        novo = Node(dado)

        if self.esta_vazia():
            self.inicio_lista = novo
            self.fim_lista = novo
        else:
            self.fim_lista.proximo = novo
            self.fim_lista = novo

    def remover_inicio(self):
        if self.esta_vazia():
            print("Lista vazia.")
            return None

        remove = self.inicio_lista
        self.inicio_lista = self.inicio_lista.proximo

        if self.inicio_lista is None:
            self.fim_lista = None

        return remove.dado

    def exibir(self):
        if self.esta_vazia():
            print("Lista vazia.")
            return

        atual = self.inicio_lista
        while atual:
            contato = atual.dado
            print(f"Nome: {contato['nome']} | Telefone: {contato['telefone']}")
            atual = atual.proximo

# Demonstre com uma lista de contatos (nome, telefone): adicione 3 contatos, exiba, remova o primeiro e exiba novamente.

contatos = ListaEncadeada()

contatos.adicionar({"nome": "Machado de Assis", "telefone": "1111-1111"})
contatos.adicionar({"nome": "Clarice Lispector", "telefone": "2222-2222"})
contatos.adicionar({"nome": "Carlos Drummond de Andrade", "telefone": "3333-3333"})

contatos.exibir()

contatos.remover_inicio()

contatos.exibir()