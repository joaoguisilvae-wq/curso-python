nome = input("Digite um nome ")

tamanho_nome = len(nome)


while tamanho_nome >= 1:
    letra_nome = nome[-tamanho_nome]
    tamanho_nome -= 1
    print(letra_nome)
