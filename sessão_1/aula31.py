v1 = "a"
v2 = "a"
v3 = "b"


print(id(v1))
print(id(v2))
print(id(v3))

print(10 * "-")

condicao = False
passou_no_if = None

if condicao:
    passou_no_if = True
    print("Algo aqui")
else:
    print("Outra coisa aqui")

if passou_no_if is True:
    print("Tu tens atingiu a condicao")
elif passou_no_if is None:
    print("Good lucky")
else:
    ("Final secreto")
