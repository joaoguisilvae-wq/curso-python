primeiro_nome = input("Digite seu primeiro nome ")

try:
    letras_nome = len(primeiro_nome)

    nome_curto = letras_nome <= 4
    nome_medio = letras_nome <= 6 and len(primeiro_nome) >= 5
    nome_longo = letras_nome > 6

    if letras_nome >= 2:
        if nome_curto:
            print(f"Seu nome é muito curto {primeiro_nome}")

        elif nome_medio:
            print(f"Seu nome é tem tamanho mediano {primeiro_nome}")

        elif nome_longo:
            (f"Seu nome é bem longo {primeiro_nome}")

        else:
            print(f"{primeiro_nome} isso sequer é um nome?")
    else:
        ("Esse nome ta meio curto dms né")
except:
    ...
