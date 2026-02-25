email = ""

while '@' not in email:
    email = input("Digite o seu email: ")

    if '@' not in email:
        print("Email inválido! Tente novamente")

print("Email cadastrado com sucesso:", email)