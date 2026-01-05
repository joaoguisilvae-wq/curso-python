numero_str = input("Digite um num: ")

try:
    print("str:", numero_str)
    numero_float = float(numero_str)
    print("float:", numero_float)
    print(f"O dobro de {numero_float} é {numero_float * 2}")
except:
    print("Isso n é um numero")
