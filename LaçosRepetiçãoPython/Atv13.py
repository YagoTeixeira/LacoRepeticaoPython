numero = int(input("Digite um número: "))

contador = 0

for contador in range (1,11):
    multiplicacao = numero * contador
    print(numero,"x",contador,"=",multiplicacao)
    contador += 1