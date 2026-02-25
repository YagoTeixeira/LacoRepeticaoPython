cadastro_nomes = []
saida = input("Digite 'sair' ou 'ficar', no processo de cadastro: ")

while 'sair' not in saida :
    nome = input("Digite o seu nome: ")
    saida = input("Digite 'sair' ou 'ficar', no processo de cadastro: ")
    cadastro_nomes.append(nome)

print(cadastro_nomes)