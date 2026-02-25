usuarios = ["online", "offline", "online", "offline", "online", "online", "offline"]

contador = 0 
for usuario in usuarios:
    if usuario == "online":
        contador += 1 

print("Total de usuários online:",contador)
