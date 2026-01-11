print("Vamos fazer a lista de compras!")

sessoes = []

while True:
    primeiro_input = input(
        "Criar nova sessão [c] ou adicionar item em sessão existente [a] "
    ).lower()

    if primeiro_input == "c":
        add_sessao = input("Qual a sessão que deseja inserir ex: produtos de limpeza ")
        sessoes.append(add_sessao)

    elif primeiro_input == "a":
        print(f"Sessões disponiveis: ")

        for indice, sect in enumerate(sessoes):
            print(indice, sect)

        qual_sessao = input("Qual das sessões acima quer adentrar")

        if qual_sessao not in sessoes:
            print("Acesse uma sessão valida")
            continue

        condicao = True

        while condicao:

            if qual_sessao:
                print(sessoes[indice])
                oque_fazer = input(
                    "[a]dicionar, [e]xcluir ou [m]ostrar itens, [v]oltar: "
                ).lower()

            if oque_fazer == "v":
                condicao = False

            if oque_fazer == "a":
                adicionar_na_lista = input("Oque deseja inserir na lista: ")
                lista = list(sessoes[indice])
                lista.append(adicionar_na_lista)
                continue

            elif oque_fazer == "e":
                excluir = input("Oque deseja excluir: ")
                lista.pop(indice)
                continue
            elif oque_fazer == "m":
                lista = list(sessoes[indice])
                print(lista)

    else:
        print("Insira uma resposta valida")
