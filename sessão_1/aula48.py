lista = [1, 2, 3, 4]
num = lista[2]
del lista[3]
lista.append(4)
lista.append(5)
lista.pop()
lista.append(6)
lista.append(7)
retirado = lista.pop()
print(lista, retirado, "foi retirado")
lista.insert(2, 2.5)
lista.pop(3)
print(lista)

lista2 = ["a", "v", "c"]
lista3 = lista + lista2
print(lista3)

lista_a = [1, 2, 3]
lista_b = [4, 5, 6]

lista_a.extend(lista_b)
print(lista_a)

listaz = [1, "algo"]
listan = listaz.copy()
listam = listaz

listaz[1] = "outra coisa"
print(listam)
print(listan)
