frase = "O python é uma linguagem de programação multiparadigma. Python foi criado por Guido van Rossum.".lower()

i = 0
apareceu_mais_vezes = 0
letra_que_apareceu_mais_vezes = ""
empate = ""
while i < len(frase):
    letra_atual = frase[i]
    quantas_vezes_letra_apareceu = frase.count(letra_atual)

    if letra_atual == " ":
        i += 1
        continue

    if quantas_vezes_letra_apareceu > apareceu_mais_vezes:
        apareceu_mais_vezes = quantas_vezes_letra_apareceu
        letra_que_apareceu_mais_vezes = letra_atual
    elif (
        quantas_vezes_letra_apareceu == apareceu_mais_vezes
        and letra_atual != letra_que_apareceu_mais_vezes
    ):
        empate = letra_atual

    i += 1


if empate:
    print(
        f"As letras que apareceram mais vezes foram {letra_que_apareceu_mais_vezes, empate} e aparceu: {apareceu_mais_vezes}x"
    )
print(f"{letra_que_apareceu_mais_vezes=} e aparceu: {apareceu_mais_vezes}x")
