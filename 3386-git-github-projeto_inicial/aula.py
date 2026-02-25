       # bilbioteca random para gerar um numero aleatorio entre 1 e 10
import random

# variaveis para funcionamento do jogo
numero_tentativas = 0
numeromaximo_tentativas = 5
numero_aleatorio = random.randint(1, 20)

# escolhendo a dificuldade do jogo
print("Escolha a dificuldade do jogo sendo facil 10 tentativas, médio 7 tentativas, dificil 5 tentativas e impossivel 3 tentativas.")
dificuldade = input("Facil, Médio, Dificil, Impossivel: ").lower()

# condicional para as dificuldades
if dificuldade == "facil":
        numeromaximo_tentativas = 10
        rodadas = (11)
    

elif dificuldade == "médio":
        numeromaximo_tentativas = 7
        rodadas = (8)
       

elif dificuldade == "dificil":
        numeromaximo_tentativas = 5
        rodadas = (6)

elif dificuldade == "impossivel":
        numeromaximo_tentativas = 3
        rodadas = (4)

        # loop infinito para o jogo
while True:
        # loop para limitar o número de tentativas
    for i in range(1, rodadas):
        numero_escolhido = int(input("Escolha um número entre 1 e 20: "))
        print()
        numero_tentativas += 1
            # verificando se o número escolhido é igaul ao número aleatorio
        if numero_escolhido == numero_aleatorio:
            print("Parabéns! Você acertou o número.")
            print(f"Número de tentativas: {numero_tentativas}")
            break

            # verificando se o número escolhido é menor que o número aleatorio
        elif numero_escolhido < numero_aleatorio:
            print("O número aleatorio é maior")
            print(f"Você tem {(numeromaximo_tentativas-numero_tentativas)} tentativas restantes.")
            print()
                    
            # verificando se o número escolhido é maior que o número aleatorio
        elif numero_escolhido > numero_aleatorio:
            print("O número aleatório é menor.")
            print(f"Você tem {(numeromaximo_tentativas-numero_tentativas)} tentativas restantes.")
            print()

            # exibindo mensagem de fim de jogo caso o jogador esgote todas as tentativas
    print("Você esgotou todas as suas tentativas. O número era: ", numero_aleatorio)

    # perguntando se o jogador vai continuar jogando
    jogar_novamente = input("Deseja jogar novamente? (s/n): ")
                
    # criando uma condição para reiniciar o jogo caso o jogador queira jogar novamente
    if jogar_novamente.lower() == 's':
        numero_tentativas = 0
        numero_aleatorio = random.randint(1, 20)
    else:
        print("Obrigado por jogar! Até a próxima.")
        break