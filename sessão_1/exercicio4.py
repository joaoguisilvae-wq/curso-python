nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")
# numNome = len(nome) - 1

if nome and idade:
    print(f"Seu nome é {nome}")
    print(f"Seu nome ao contrario é {nome[::-1]}")

    if " " in nome:
        print(f"Seu nome tem espaços")

    else:
        print(f"Seu nome não tem espaços")

    print(f"Seu nome tem {len(nome)} letras")
    print(f"A primeira letra do sue nome é nome {nome[0]}")
    # print(f"A última letra do sue nome é {nome[numNome]}")
    print(f"A última letra do sue nome é {nome[-1]}")
else:
    print("Você deixou campos vazios")
