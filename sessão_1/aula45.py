# oq o for faz:
texto = "Algo"  # ou texto = "Algo".__iter__()
iterador = iter(texto)
# print(texto)

# print(next(texto))  # ou __next__()
# print(next(texto))  # ou __next__()
# print(next(texto))  # ou __next__()
# print(next(texto))  # ou __next__()

while True:
    try:
        letra = next(iterador)
        print(letra)
    except StopIteration:
        break
