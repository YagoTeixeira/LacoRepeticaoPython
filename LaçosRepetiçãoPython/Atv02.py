login = 0 

while login < 3:
    email = input("Digite o seu email: ")
    senha = input("Digite a sua senha: ")
    
    if email == 'yago@gmail.com' and senha == '12345':
        print("Acesso permitido.")
        exit()

    elif login == 2:
        print("Conta bloqueada.")
        exit()

    else:
        print("Acesso negado.")
        login += 1


