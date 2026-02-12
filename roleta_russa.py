# Escreva um programa que, ao iniciar gera um valor aleatório de 1 a 10 e permite que o usuário chute um número até que o valor aleatório gerado no início do programa seja chutado corretamente.
# O programa deve informar se o chute foi acima, abaixo ou igual ao valor aleatório gerado no início do programa.

import random


def game():
    print("Que comecem os jogos!!")

    numero_secreto = random.randint(1, 10)

    while True:
        chute = int(input("Digite um número de 1 a 10: "))

        if chute == numero_secreto:
            print("🎉 É IGUAL !! Você acertou!")

            rpt = input("Mais UMA? S-Sim ou N-Não: ")
            if rpt.lower() in ["s", "sim"]:
                return game()   # reinicia o jogo
            else:
                break

        elif chute > numero_secreto:
            print("⬇️ Uuuu MUITO ALTO")

        else:
            print("⬆️ Uuuu MUITO BAIXO")


def questao():
    print("Bem Vindo!!")
    qst = input("Deseja jogar? S-Sim ou N-Não: ")

    if qst.lower() in ["s", "sim"]:
        game()
    else:
        print("Até a próxima!")


questao()

