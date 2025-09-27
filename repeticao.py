numero = int(input("digite o numero que você dejeja calcular na tabuada:"))
for i in range(1, 11):
    resultado = numero * 1
    print(resultado)

print("agora a tabuada será feita com um laço do tipo while")
contagem = 1
while contagem < 11:
    resultado = numero * contagem 
