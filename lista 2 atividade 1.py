peso = float(input("Digite o seu peso: "))

altura = float(input("Digite a sua altura: "))

imc = peso / (altura ** 2)

print(f"Seu IMC é: {imc}")

if imc < 18.5:
    print("Abaixo do peso")

elif 18.5 <= imc <= 24.9:
    print("Peso normal.")

elif imc > 30:
    print("Acima do peso")

else: 
    print("")