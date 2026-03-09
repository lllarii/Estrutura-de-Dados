# Questão 8 
# Usando uma classe, implemente um verificador de expressões com parênteses balanceados. O programa deve receber uma expressão matemática como string e verificar se os parênteses estão corretamente balanceados. Teste com pelo menos 4 expressões diferentes e explique o algoritmo com comentários.

class Verificador:

    def verificar(self, expressao): #recebe a expressão matemática
        lista = []

        # percorre cada caractere da expressão
        for char in expressao:

            # se encontrar "(" adiciona na lista
            if char == "(":
                lista.append(char)

            # se encontrar ")" tenta remover item
            elif char == ")":
                if len(lista) == 0:
                    # encontrou ")" sem "(" correspondente
                    return False
                lista.pop()

        # se a lista estiver vazia, está balanceado
        if len(lista) == 0:
          return True
        else:
            return False

# 4 expressões para teste
expressoes= ["(2+3)*(5-1)", "((2+3)*5)", "(2+3)*5)", "(2+(3)*5))"]

# Instanciando
verificador = Verificador()

for i in expressoes:
    if verificador.verificar(i):
        print(i, "-> Parênteses balanceados")
    else:
        print(i, "-> Parênteses não balanceados")