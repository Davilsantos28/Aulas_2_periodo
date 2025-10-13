def celsius_farenheit(celsius):
    farenheit = (celsius * 9/5) + 32
    return farenheit

def farenheit_celsius(farenheit):
    celsius = (farenheit - 32) * 5/9
    return celsius

def menu():
    print("Selecione a opção desejada:")
    print("1. Converter Celsius para Farenheit")
    print("2. Converter Farenheit para Celsius")
    opcao = int(input("Digite o número da opção: "))

    if opcao == 1:
        celsius = float(input("Digite a temperatura em Celsius: "))
        farenheit = celsius_farenheit(celsius)
        print(f"{celsius} graus Celsius é igual a {farenheit} graus Farenheit.")
    elif opcao == 2:
        farenheit = float(input("Digite a temperatura em Farenheit: "))
        celsius = farenheit_celsius(farenheit)
        print(f"{farenheit} graus Farenheit é igual a {celsius} graus Celsius.")
 

menu()