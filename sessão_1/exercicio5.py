str_num = input("Digite um numero INTEIRO: ")

try:
    int_num = int(str_num)
    resto_num_por_2 = int_num % 2

    if resto_num_por_2 == 1:
        print("O número inteiro é impar")
    else:
        print("O número inteiro é par")
except:
    print("O número não é inteiro")
