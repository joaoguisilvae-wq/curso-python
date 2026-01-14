# split - divide str ou list
# join - une str ou list

frase = "      Olha    ,     que legal    "

lista_palavras_cruas = frase.split(",")

lista_palavras = []

for i, frase in enumerate(lista_palavras_cruas):
    lista_palavras.append(lista_palavras_cruas[i].strip())


print(lista_palavras_cruas)
print(lista_palavras)


frases_unidas = ", ".join(lista_palavras)
print(frases_unidas)
