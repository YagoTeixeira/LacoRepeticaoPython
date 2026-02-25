saldo = 1000 
valor = float(input("Digite o valor que deseja sacar: "))

while valor > saldo:
    print("Saldo insuficiente")
    valor = float(input("Digite o valor que deseja sacar: "))

if valor < saldo:
    resto = saldo - valor
    print ("Saldo restante:",resto)