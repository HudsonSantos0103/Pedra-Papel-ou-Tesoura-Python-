import random

opcoes = ["pedra", "papel", "tesoura"]

print("Pedra, Papel ou Tesoura")
print("Digite pedra, papel ou tesoura")

usuario = input("Sua escolha: ").lower()
pc = random.choice(opcoes)

print(f"Computador escolheu: {pc}")

if usuario == pc:
    print("Empate!")
elif (
    (usuario == "pedra" and pc == "tesoura") or
    (usuario == "papel" and pc == "pedra") or
    (usuario == "tesoura" and pc == "papel")
):
    print("Você ganhou!")
elif usuario not in opcoes:
    print("Escolha inválida!")
else:
    print("Você perdeu!")
