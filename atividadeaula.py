print("BEM-VINDO AO JOGO DE ADVINHAÇÃO!")
print("Nesse jogo dois jogadores digitam números diferentes e um terceiro maior ou menor q o jogador02")

numeroJogador01 = int(input("Jogador 01 insira seu número: "))
print("\n" * 10)
numeroJogador02 = int(input("Jogador 02 insira seu número: "))

while numeroJogador01 == numeroJogador02:
    print("O número inserido é igual ao do jogador 01, por favor insira outro número")
    numeroJogador02 = int(input("Jogador 02 insira seu número: "))

print("\n" * 10)

print("Jogador 03 o número digitado pelo jogador 01 é maior ou menor que o número digitado pelo jogador 02?")
palpite = input("1- MAIOR 2- MENOR: ")

while palpite != "1" and palpite != "2":
    print("O palpite deve ser apenas 1 para MAIOR ou 2 para MENOR")
    palpite = input("1- MAIOR 2- MENOR: ")

if(numeroJogador01 > numeroJogador02):
    if(palpite == 1):
        print(f"Você errou! Os numeros foram: {numeroJogador01} e {numeroJogador02}")
    else:
        print(f"Voce acertou! Os numeros foram: {numeroJogador01} e {numeroJogador02} respectivamente")
