try:

    while True:
        cpf = input("Digite um cpf. Ex: 746.824.890-70: ")
        cpf_sem_caracteres = cpf.replace(".", "").replace("-", "").replace(" ", "")

        nove_primeiros_digitos = cpf_sem_caracteres[:9]

        digito_dez = 0
        digito_onze = 0

        if len(cpf_sem_caracteres) == 11:
            digito_dez = int(cpf_sem_caracteres[9])
            digito_onze = int(cpf_sem_caracteres[10])

        elif len(cpf_sem_caracteres) != 11:
            print("Digite 11 números")
            continue

        if cpf_sem_caracteres == cpf_sem_caracteres[0] * 11:
            print("CPF inválido: todos os dígitos são iguais")
            continue

        valor_final = 0

        multiplicador = 10

        primeiro_digito = 0
        segundo_digito = 0

        for i, num in enumerate(nove_primeiros_digitos):
            cpf_int = int(nove_primeiros_digitos[i])

            valor_final += cpf_int * multiplicador

            multiplicador -= 1

        resto = valor_final % 11

        if resto < 2:
            primeiro_digito = 0

        elif resto >= 2 and resto <= 9:
            primeiro_digito = 11 - resto

        dez_primeiros_digitos = nove_primeiros_digitos + str(digito_dez)

        valor_final = 0

        multiplicador = 11
        cpf_int = 0

        for i, num in enumerate(dez_primeiros_digitos):
            cpf_int = int(dez_primeiros_digitos[i])

            valor_final += cpf_int * multiplicador

            multiplicador -= 1

        resto = valor_final % 11

        if resto < 2:
            segundo_digito = 0

        elif resto >= 2 and resto <= 10:
            segundo_digito = 11 - resto

        if digito_dez == primeiro_digito and digito_onze == segundo_digito:
            print(f"O {cpf=} é valido")
            break
        elif digito_dez == primeiro_digito and digito_onze != segundo_digito:
            print("O segundo número verificador esta incorreto")
            continue
        elif digito_dez != primeiro_digito and digito_onze == segundo_digito:
            print("O primeiro número verificador esta incorreto")
            continue
        else:
            print("O CPF é invalido")
            continue


except ValueError:
    print("Apenas números, pontos e traços")
except IndexError:
    print("Digite os 11 digitos")
