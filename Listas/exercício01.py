# Questão 1

# Crie uma lista heterogênea em Python com pelo menos 5 elementos de tipos diferentes (int, float, string, bool). Em seguida:
lista= [1, 2.0, "3", False, "Quinto elemento"]

# ● (a) Imprima o tipo de cada elemento usando type()
print(type(lista[0]))
print(type(lista[1]))
print(type(lista[2]))
print(type(lista[3]))
print(type(lista[4]))

# ● (b) Acesse e imprima o primeiro e o último elemento pelo índice
print(lista[0])
print(lista[-1])

# ● (c) Altere o segundo elemento para o valor 99
lista[1]= 99

# ● (d) Exclua o terceiro elemento usando del
del(lista[2])

# ● (e) Imprima a lista final
print(lista)