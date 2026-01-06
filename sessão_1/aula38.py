qntd_linha = 10
qntd_coluna = 10

linha = 1

# minha logica
# while linha <= qntd_linha:
#     print(linha)
#     linha_str = str(linha)

#     linha += 1

#     if qntd_coluna:
#         print(linha_str * qntd_coluna)


while linha <= qntd_linha:
    coluna = 1

    while coluna <= qntd_coluna:
        print(f"{linha=} {coluna=}")
        coluna += 1

    linha += 1

# while linha <= qntd_linha:
#     coluna = 1

#     while coluna <= qntd_coluna:
#         print(f"{linha} X {coluna} = {linha *coluna}")
#         coluna += 1

#     linha += 1
