def conversor(celsius, fahrenheit, opcao):
    if opcao == 1:
        return (celsius * 9/5) + 32
    elif opcao == 2:
        return (fahrenheit - 32) * 5/9
    else:
        print("Opção inválida.")
        return None
    