nome = input("Digite o seu nome completo: ")

contadorvogais = 0

for caractere in nome:
    if caractere in "aeiouAEIOU":
        contadorvogais += 1

print(f"O total de vogais é: {contadorvogais}")