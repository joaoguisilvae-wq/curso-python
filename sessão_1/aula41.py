# while else
# else é executado dps do while  rodar completamente
# se tem um break antes ele nn é executado

string = input("digite algo ")

encontrar = input("oq quer encontrar na palavra acima? ")


i = 0
while i <= len(string):
    letra = string[i]

    if letra == f"{encontrar}":
        print(f"Achei a letra {encontrar} na casa {i + 1}")
    else:
        print(letra)
    i += 1

    if i == len(string) and encontrar:
        break
else:
    print(f"Não encontrei {encontrar} na string")
