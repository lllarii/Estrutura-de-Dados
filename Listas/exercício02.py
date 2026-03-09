#  Questão 2
# Crie 2 listas— uma com 5 nomes (João, Maria, Kleber, Caio, Sarah) e outra com 5 saldos em reais (2350.20, 540.50, 300.00, 830.15, 150.00). Usando laços de repetição, imprima os dados no formato:
nome=["João  ", "Maria ", "Kleber", "Caio  ", "Sarah "]
valor=[2350.20, 540.50, 300.00, 830.15, 150.00]

# LISTA DE CLIENTES - BANCO XXXXXXXX NOME      SALDO nome0     saldo0 ...

print("**LISTA DE CLIENTES - BANCO WILL MASTER**")
print("     ")
print(" NOME               SALDO")
for i in range(5):
    print(nome[i],'          R$',valor[i])