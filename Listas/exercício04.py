# Questão 4 
# Usando uma classe (com métodos enqueue, dequeue, isEmpty, size), implemente uma fila de contatos para call center. O menu deve oferecer:
# ●	Opção 1: Inserir Contato (solicitar nome e telefone)
# ●	Opção 2: Chamar próximo contato (dequeue e exibir dados)
# ●	Opção 3: Sair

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

listaCont= Queue()
loop= True

while (loop):

    print("**** CALL CENTER ****")
    print("        MENU         ")
    print("1- Adicionar novo contato")
    print("2- Atender a fila")
    print("3- Sair")
    opcao= input("Por favor, escolha uma opção: ")
    op= int(opcao)

    if(op == 1):
        inNome= input("Digite o nome do contato: ")
        inTel= input("Digite o telefone do contato: ")
        listaCont.enqueue(inNome + " " + inTel)
    elif (op == 2):
        if listaCont.isEmpty():
            print("Fila vazia.")
        else:
            print(listaCont.dequeue())

    else:
        print("Obrigado por utilizar o nosso sistema :)")
        loop= False
