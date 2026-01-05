# in e not in
nome = "Otavio"

# print(nome[0], nome[1] ,nome[2], nome[3], nome[4], nome[5])

print("a" in nome)
print("vio" in nome)
print(10 * "-")
print("vio" not in nome)

sobrenome = input("Qual seu sobrenome? ")

print(f"Ok senhor {sobrenome}, agora diga")

encontrar = input("Oque quer encontar no seu sobrenome? ")

if encontrar in sobrenome:

    print(f"{encontrar} está em {sobrenome}")
else:

    print(f"{encontrar} não esta em {sobrenome}")
