# Questão 9 
# Implemente em Python uma Lista Duplamente Encadeada (campos: dado, proximo, anterior). A classe deve conter:
# ●	Node com dado, proximo e anterior

class Node:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        self.anterior = None

# ●	Métodos: adicionar_fim(), adicionar_inicio(), remover_fim(), remover_inicio(), exibir_frente_para_tras(), exibir_tras_para_frente(), tamanho()

class ListaEncadeada:
    def __init__(self):
        self.inicio_lista = None
        self.fim_lista = None

    def adicionar_fim(self, dado):
        novo = Node(dado)

        if self.inicio_lista is None:
            self.inicio_lista = novo
            self.fim_lista = novo
        else:
            novo.anterior= self.fim_lista
            self.fim_lista.proximo = novo
            self.fim_lista = novo
    
    def adicionar_inicio(self, dado):
        novo = Node(dado)

        if self.inicio_lista is None:
            self.inicio_lista = novo
            self.fim_lista = novo
        else:
            novo.proximo = self.inicio_lista
            self.inicio_lista.anterior = novo
            self.inicio_lista = novo

    def remover_inicio(self):
        if self.inicio_lista is None:
            print("Lista vazia.")
            return None

        remove = self.inicio_lista
        self.inicio_lista = self.inicio_lista.proximo

        if self.inicio_lista is None:
            self.fim_lista = None
        else:
            self.inicio_lista.anterior = None

        return remove.dado
    
    def remover_fim(self):
        if self.fim_lista is None:
            print("Lista vazia.")
            return None

        remove = self.fim_lista
        if self.inicio_lista == self.fim_lista:
            self.inicio_lista = None
            self.fim_lista = None
        else:
            self.fim_lista = self.fim_lista.anterior
            self.fim_lista.proximo = None

        return remove.dado

    def exibir_frente_para_tras(self):
        if self.inicio_lista is None:
            print("Lista vazia.")
            return

        atual = self.inicio_lista
        while atual:
            contato = atual.dado
            print(f"Nome: {contato['nome']} | Telefone: {contato['telefone']} | Email: {contato['email']}")
            atual = atual.proximo

    def exibir_tras_para_frente(self):
        if self.inicio_lista is None:
            print("Lista vazia.")
            return

        atual = self.fim_lista
        while atual:
            contato = atual.dado
            print(f"Nome: {contato['nome']} | Telefone: {contato['telefone']} | Email: {contato['email']}")
            atual = atual.anterior
    
    def tamanho(self):
      contador = 0
      atual = self.inicio_lista

      while atual:
          contador += 1
          atual = atual.proximo

      return contador

# Demonstre com uma agenda de contatos (nome, telefone, email) realizando todas as operações.

contatos = ListaEncadeada()

contatos.adicionar_inicio({"nome": "Machado de Assis", "telefone": "1111-1111", "email": "machado@gmail.com"})
contatos.adicionar_inicio({"nome": "Carla Madeira", "telefone": "4444-4444", "email": "carla@gmail.com"})
contatos.adicionar_fim({"nome": "Clarice Lispector", "telefone": "2222-2222", "email": "clarice@gmail.com"})
contatos.adicionar_fim({"nome": "Carlos Drummond de Andrade", "telefone": "3333-3333", "email": "drummond@gmail.com"})

contatos.exibir_frente_para_tras()

contatos.remover_inicio()

contatos.remover_fim()

contatos.exibir_tras_para_frente()

print(contatos.tamanho())