soma = []

while 0 not in soma:
    numero = float(input("Digite um número: "))
    soma.append(numero)
    
print(soma)
print(sum(soma))