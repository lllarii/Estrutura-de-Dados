# Questão 3
# Usando uma classe (com métodos push, pop, peek, isEmpty, size), implemente o um gerenciador de pilha de tarefas. As tarefas são strings. O menu deve oferecer:
# ● Opção 1: Inserir tarefa na pilha
# ● Opção 2: Obter a próxima tarefa da pilha
# ● Opção 3: Sair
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
    def size(self):
        return len(self.items)

listaTask= Stack()
loop= True

while (loop):

    print("**** TAREFA TECH ****")
    print("        MENU         ")
    print("1- Adicionar uma nova tarefa")
    print("2- Ver próxima tarefa")
    print("3- Sair")
    opcao= input("Por favor, escolha uma opção: ")
    op= int(opcao)

    if(op == 1):
        inTarefa= input("Digite a tarefa: ")
        listaTask.push(inTarefa)
    elif(op == 2):
        if listaTask.isEmpty():
            print("Nenhuma tarefa na pilha.")
        else:
            print("Tarefa " + str(listaTask.size()) + " - " + listaTask.peek())
    else:
        loop=False