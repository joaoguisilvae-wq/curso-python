lista = ["Jg", "Madu", "miguel"]
lista.append("Algo")

lista_numerada = enumerate(lista)

print(lista_numerada)  # para funcionar passar o tipo para tuple ou list

for str in lista_numerada:
    print(str)

for str in lista_numerada:  # o segundo nn funciona
    print(str)

for indice, nome in enumerate(lista):
    print(indice, nome)

# ==

for str in enumerate(lista):
    for valor in str:
        print(valor)
