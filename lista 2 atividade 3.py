saldo = 500.0

while True:
    print("Menu")
    print("(1) Depositar")
    print("(2) Sacar")
    print("(3) Sair")
    
    escolha = input("Digite o número de sua opção: ")

    if escolha == "1":
        valor = float(input("Digite o valor a depositar: R$"))
        saldo += valor
        print(f"Depósito realizado! Saldo atual: {saldo: .2f}")

    elif escolha == "2":
        valor = float(input("Digite o valor para sacar: R$ "))
        if valor <= saldo:
            saldo -= valor
            print(f"Saque realizado! Saldo atual: R$ {saldo:.2f}")
        else:
            print("Saldo insuficiente!")
    
    # Opção Sair
    elif escolha == "3":
        print("Saindo do programa...")
        break
    
    # Opção inválida
    else:
        print("Opção inválida! Digite 1, 2 ou 3.")