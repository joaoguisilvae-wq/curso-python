print("Vamos fazer a lista de compras!")

sessoes = []


while True:

    primeiro_input = input(
        "Criar nova sessão [c] ou adicionar item em sessão existente [a]? "
    ).lower()

    if primeiro_input == "c":
        add_sessao = input("Qual a sessão que deseja inserir ex: produtos de limpeza ")
        sessoes.append([add_sessao])
        print(f"Sessão '{add_sessao}' criada com sucesso!")

    elif primeiro_input == "a":
        if not sessoes:
            print("Nenhuma sessão disponivel")
            continue

        print("Sessões disponíveis:")
        for indice, sessao in enumerate(sessoes):
            print(f"{indice}: {sessao[0]}")

        qual_sessao = input("Qual das sessões acima quer adentrar?, somente numeros! ")
        qual_sessao_int = int(qual_sessao)

        if qual_sessao_int < 0 or qual_sessao_int >= len(sessoes):
            print("Número invalido")
        sessao_atual = sessoes[qual_sessao_int]

        while True:

            print(f"Você está em: '{sessao_atual[0]}'")

            oque_fazer = input(
                "[a]dicionar, [e]xcluir ou [m]ostrar itens, [v]oltar: "
            ).lower()

            if oque_fazer == "v":
                print("Voltando!")
                break

            if oque_fazer == "a":
                adicionar_na_lista = input("Oque deseja inserir na lista: ")
                if adicionar_na_lista:
                    sessao_atual.append(adicionar_na_lista)
                    print(
                        f"'{adicionar_na_lista}' adicionado à sessão '{sessao_atual[0]}'."
                    )
                else:
                    print("Item vazio ignorado.")
                continue

            elif oque_fazer == "e":

                for indice, item in enumerate(sessao_atual[1:], start=1):
                    print(f"  {indice}: {item}")
                try:
                    indicex = int(input("Índice do item a excluir: "))
                    indicex_int = int(indicex)

                    if indicex_int < 0 or indicex_int >= len(sessao_atual) - 1:
                        print("Número invalido")
                    removido = sessao_atual.pop(indicex_int)
                    print(f"'{removido}' removido.")
                except:
                    print("Índice inválido.")

            elif oque_fazer == "m":
                if len(sessao_atual) <= 1:
                    print("  (nenhum item)")
                else:
                    for i, item in enumerate(sessao_atual[1:], start=1):
                        print(f"  {i - 1}: {item}")

            else:
                print("Insira uma resposta valida")
