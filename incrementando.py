# Crie um programa que recba um número e o incremente 1 por 10 vezez 

def maisDez():
    try:
        num = int(input("Digite um número: "))
    except ValueError:
        print("Você precisa digitar um número válido!")
        return maisDez()
    

    for i in range(10):
        num += 1
        print(f"Incremento {i + 1}: {num}")

maisDez()
