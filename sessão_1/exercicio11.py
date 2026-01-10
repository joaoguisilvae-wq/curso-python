palavra_secreta = "bolonhesa"
palavra_secreta_escondida = len(palavra_secreta) * "*"

letra_do_usuario = ""

tentativas = 15

letras_obtidas_corretas = ""
letras_obtidas = ""


try:
    while tentativas > 0:

        letra_do_usuario = input("Digite UMA letra: ").lower()

        if len(letra_do_usuario) > 1:
            print("Coloque apenas uma letra")
            continue

        if letra_do_usuario not in letras_obtidas:
            if letras_obtidas == "":
                letras_obtidas += f"{letra_do_usuario}"

            elif letra_do_usuario not in letras_obtidas:
                letras_obtidas += f", {letra_do_usuario}"

        if letra_do_usuario in palavra_secreta:
            print(f"{palavra_secreta_escondida} Contém {letra_do_usuario}")

            if letras_obtidas_corretas == "":
                letras_obtidas_corretas += f"{letra_do_usuario}"

            elif (
                letra_do_usuario in palavra_secreta
                and letra_do_usuario not in letras_obtidas_corretas
            ):
                letras_obtidas_corretas += f", {letra_do_usuario}"

            else:
                if letra_do_usuario in letras_obtidas:
                    print("Outra letra por favor")
                    continue

            print(f"As letras corretas são: {letras_obtidas_corretas}")
            print(f"As letras que você ja testou são: {letras_obtidas}")

        else:
            print("Esta letra está incorreta")

        tentativas -= 1
        print(f"Tentativas restantes = {tentativas}")

        chutar = input("Quer chutar qual a palavra? [s]im: ").lower()

        if chutar == "s":

            confirm = input("Tem certeza? isso ira zerar suas chances! [s]im: ").lower()
            if confirm == "s":

                palavra_chutada = input("Digite a palavra: ").lower()
                if palavra_chutada == palavra_secreta:
                    print("Parabens vc ganhou!!")
                else:
                    print("Você errou, mais sorte da próxima")

    else:
        palavra_chutada = input("Digite a palavra: ").lower()
        if palavra_chutada in palavra_secreta:
            print("Parabens vc ganhou!!")
        else:
            print("Você errou, mais sorte da próxima")


except:
    ...
# import os

# while True:

#     letra_do_usuario = input("Digite UMA letra: ")
#     tentativas = 0
#     tentativas += 1

#     if len(letra_do_usuario) > 1:
#         print("Coloque apenas uma letra")
#         continue

#     if letra_do_usuario in palavra_secreta:
#         letras_obtidas_corretas += letra_do_usuario

#     palavra_formada = ""
#     for letra_secreta in palavra_secreta:
#         if letra_secreta in letras_obtidas_corretas:
#             palavra_formada += letra_secreta
#         else:
#             palavra_formada += "*"

#     print(palavra_formada)

#     if palavra_formada == palavra_secreta:
#         os.system("cls")
#         print("Parabens vc ganhou!")
#         print(f"A palavra era {palavra_formada}")
#         print(f"Numero de tentativas: {tentativas}")
#         tentativas = 0
#         letras_obtidas_corretas = ""
