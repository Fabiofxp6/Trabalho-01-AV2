# Q2 - Conversor de Temperatura
# Conversão entre Celsius e Fahrenheit
# Obrigração: criar um arquivo conversor.py e importar as funções
# import conversor
from conversor import conversor

print("Conversor de Temperatura")
print("1. Celsius para Fahrenheit")
print("2. Fahrenheit para Celsius")
opcao = int(input("Escolha uma opção (1 ou 2): "))

if opcao == 1:
    celsius = float(input("Digite a temperatura em Celsius: "))
elif opcao == 2:
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
else:
    print("Opção inválida.")

resultado = conversor(celsius if opcao == 1 else None, fahrenheit if opcao == 2 else None, opcao)
if resultado is not None:
    if opcao == 1:
        print(f"{celsius}°C é igual a {resultado}°F")
    else:
        print(f"{fahrenheit}°F é igual a {resultado}°C")
