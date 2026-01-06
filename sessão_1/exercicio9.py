saiu = True
try:
    while saiu:
        sair = input("Sair? [s]im ")
        sair.lower()

        if sair == "s":
            break

        primeiro_num = input("Digite um número: ")
        segundo_num = input("Digite outro número: ")

        operador = input("Digite um operador: ")

        primeiro_num_float = float(primeiro_num)
        segundo_num_float = float(segundo_num)

        result = ""

        if operador == "+":
            result = f"{primeiro_num_float + segundo_num_float}"
            print(result)

        elif operador == "-":
            result = f"{primeiro_num_float - segundo_num_float}"
            print(result)

        elif operador == "/":
            result = f"{primeiro_num_float / segundo_num_float}"
            print(result)

        elif operador == "*":
            result = f"{primeiro_num_float * segundo_num_float}"
            print(result)

        else:
            print("Operador invalido")
            break

        continuar = input("Quer continuar? [s]im ")
        continuar.lower()

        while continuar == "s":
            continue_num = input("Digite outro número: ")

            continue_num_int = int(continue_num)
            result_int = int(result)

            operador = input("Digite um operador: ")

            if operador == "+":
                result = f"{result_int + continue_num_int}"
                print(result)
                break

            elif operador == "-":
                result = f"{result_int - continue_num_int}"
                print(result)
                break

            elif operador == "/":
                result = f"{result_int / continue_num_int}"
                print(result)
                break

            elif operador == "*":
                result = f"{result_int * continue_num_int}"
                print(result)
                break

            else:
                if result:
                    print("A primeira operação não ocorreu")
                else:
                    print("Operador invalido")
except:
    print("Digite um número valido")
