# Operadores lógicos
# and, or e not

entrada = input('[E] entrar [S] Sair: ')
senha_digitada = input("Senha: ")

senha_certa   = "123456789"

if (entrada == 'E' or entrada == 'e')  and senha_digitada == senha_certa:
    print("Entrou")
else: 
    print("Saiu")