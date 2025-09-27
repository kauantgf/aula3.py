#deferindo a palavra chave
jogador01 = input("digite o nome do jogador01 ")
jogador02 = input("digite o nome do jogador02 ")
print(f"{jogador01} - defina a palavra chave!")
palavraChave = input(f"{jogador01} digite a palavra chave: ") #exemplo de palavra chave


print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print(f"{jogador02} - TENTE ACERTAR A PALAVRA CHAVE!")
palavraChaveDigitada = input(f"{jogador02}, faca sua tentativa: ")

tentativasJogador02 = 1
while palavraChaveDigitada != palavraChave:
    print("Infelizmente você errou! 0 jogo continua")
    tentativasJogador02 = tentativasJogador02 + 1
    palavraChaveDigitada = input("Digite sua palavra Chave: ")

print(f"Parabéns! Jogador02{jogador02} você precisou de {str(tentativasJogador02)} tentativas para descobrir a palavra chave")
  
print(f"{jogador02} - defina a palavra chave!")
palavraChave = input(f"Digite a palavra chave {jogador02}: ") #exemplo de palavra chave


print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print(f"{jogador01} - TENTE ACERTAR A PALAVRA CHAVE!")
palavraChaveDigitada = input(f"{jogador01}, faca sua tentativa: ")

tentativasJogador01 = 1
while palavraChaveDigitada != palavraChave:
    print("Infelizmente você errou! 0 jogo continua")
    tentativasJogador01 = tentativasJogador01 + 1
    palavraChaveDigitada = input("Digite sua palavra Chave: ")

print(f"Parabéns! {jogador01} você precisou de {str(tentativasJogador01)} tentativas para descobrir a palavra chave")

if(jogador01 < jogador02):
    print(f"Parabéns! {jogador02} você venceu!")
elif(jogador01 > jogador02): 
    print(f"parabéns! {jogador01} você venceu!")
else:(empate)