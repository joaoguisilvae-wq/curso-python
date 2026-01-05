que_horas_sao_str = input("Tudo bem? que horas são? ")

try:
    que_horas_sao_int = int(que_horas_sao_str)

    manha = que_horas_sao_int >= 0 and que_horas_sao_int <= 11
    tarde = que_horas_sao_int >= 12 and que_horas_sao_int <= 17
    noite = que_horas_sao_int >= 18 and que_horas_sao_int <= 23

    if manha:
        print("Vlw chefe, bom dia pra vc")
    elif tarde:
        print("Boa tarde pra nós ent irm")
    elif noite:
        print("Noite pro sinhô paizão")
    else:
        print("Passe uma hora valida, 0 a 23")
except:
    print("Passe um número INTEIRO, 0 a 23")
