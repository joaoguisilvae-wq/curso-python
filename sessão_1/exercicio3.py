valor1 = input("Digite um valor ")
valor2 = input("Digite um segundo valor ")

if valor1 > valor2:
    print(f"Valor 1 ({valor1}) é maior que valor 2 ({valor2})")
elif valor2 > valor1:
    print(f"Valor 2 ({valor2}) é maior que valor 1 ({valor1})")
elif valor1 == valor2:
    print(f"Valor 1 e valor 2 são iguais {valor1} = {valor2}")
else:
    print("Algo deu errado, rode novamente!")
