# Questão 7 
# Implemente em Python uma Fila de Prioridades. Cada item possui uma prioridade inteira (menor número = maior prioridade). Métodos obrigatórios: enqueue (item, prioridade), dequeue(), exibir(), isEmpty().

class Queue:
    def __init__(self):
        self.items=[]
        self.prioridades=[]

    def isEmpty(self):
        return self.items==[]

    def enqueue(self, item, prioridade):
        if self.isEmpty():
            self.items.append(item)
            self.prioridades.append(prioridade)
            return
        if prioridade < self.prioridades[-1]:
            self.items.insert(0, item)
            self.prioridades.insert(0, prioridade)
        else:
            self.items.append(item)
            self.prioridades.append(prioridade)        

    def dequeue(self):
        return self.items.pop(0)

    def exibir(self):
        if self.isEmpty():
            print("Lista vazia.")
            return

        print(f"{self.items}")

# Demonstre com uma fila de atendimento médico: pacientes com prioridades 1 (urgente), 2 (moderado) e 3 (normal), chamando-os em ordem de prioridade.
filaPacientes= Queue()

filaPacientes.enqueue("Dan Brown", 2)
filaPacientes.enqueue("Rupi Kaur", 3)
filaPacientes.enqueue("John Green", 2)
filaPacientes.enqueue("Bell Hooks", 1)

filaPacientes.exibir()