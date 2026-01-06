# while break para
# while continue pula pro inicio


cont = 0

while cont < 100:
    cont += 1

    if cont == 6:
        print("Não vou contar o 6")
        continue

    if cont >= 10 and cont <= 20:
        print(f"Não vou contar o {cont}")
        continue

    print(cont)
