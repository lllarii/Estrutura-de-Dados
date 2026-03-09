# Questão 10 
from datetime import datetime
# Implemente em Python um sistema integrado que combine as três estruturas do documento para simular um gerenciamento de pedidos de restaurante:
# ●	FILA → pedidos chegam em ordem de chegada (FIFO)
class Queue:
    def __init__(self):
        self.items=[]

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.pop(0)
    
    def isEmpty(self):
        return self.items==[]

    def size(self):
        return len(self.items)

# ●	PILHA → pedidos prontos aguardam entrega (LIFO)
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def peek(self):
        return self.items[len(self.items)-1]
    def isEmpty(self):
        return self.items == []

# ●	LISTA Python → histórico completo com timestamp
historico=[]

# Menu: 1) Novo pedido | 2) Cozinhar próximo | 3) Entregar pedido pronto | 4) Ver histórico | 5) Ver status atual | 6) Sair
listaPedidos= Queue()
pedidosProntos= Stack()
loop= True

while loop:
    print("*** Ifood ***")
    print("1) Novo pedido")
    print("2) Cozinhar próximo pedido")
    print("3) Entregar pedido pronto")
    print("4) Ver histórico")
    print("5) Ver status atual")
    print("6) Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        pedido = input("Digite o pedido: ")
        listaPedidos.enqueue(pedido)
        historico.append(f"{datetime.now().strftime('%H:%M:%S')} - {pedido} - Pedido recebido")

    elif opcao == "2":
        if listaPedidos.isEmpty():
            print("Não há pedidos na fila.")
        else:
            pedido = listaPedidos.dequeue()
            pedidosProntos.push(pedido)
            historico.append(f"{datetime.now().strftime('%H:%M:%S')} - {pedido} - Pedido preparado")

    elif opcao == "3":
        if pedidosProntos.isEmpty():
            print("Não há pedidos prontos.")
        else:
            pedido = pedidosProntos.pop()
            historico.append(f"{datetime.now().strftime('%H:%M:%S')} - {pedido} - Pedido entregue")
            print("Pedido entregue:", pedido)

    elif opcao == "4":
        print("\n HISTÓRICO \n")
        for registro in historico:
            print(registro)

    elif opcao == "5":
        print(f"\nPedidos na fila: {listaPedidos.size()}")
        print(f"Pedidos prontos: {pedidosProntos.items}")  

    elif opcao == "6":
        print("Encerrando sistema...")
        loop = False