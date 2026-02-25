senha = []

while '1234' not in senha:
    validacao = input("Digite a sua senha: ")
    senha.append(validacao)

if validacao == '1234':
    print("Acesso Liberado!")