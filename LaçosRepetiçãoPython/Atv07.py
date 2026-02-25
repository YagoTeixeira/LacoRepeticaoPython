menu = []

while 3 not in menu:
    print("-----------------")
    print("      MENU       ")
    print("-----------------")
    print("[1] Cadastrar")
    print("[2] Listar")
    print("[3] Sair")

    escolha = int(input())
    if escolha == 1:
        nome = input("Digite o seu nome: ")
        menu.append(nome)
    elif escolha == 2:
        print(menu)
    elif escolha == 3:
        exit()
    