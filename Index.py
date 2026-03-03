# Jogo de Adivinhação 1 a 100 com dicas quente/frio e pontuação

# Requisitos obrigatórios + todos os bônus solicitados


import random


def limpar_tela():

    print("\n" * 50)



def exibir_boas_vindas():

    print("═" * 60)

    print("          BEM-VINDO AO JOGO DE ADIVINHAÇÃO 1–100          ")

    print("═" * 60)

    print("Tente descobrir o número secreto entre 1 e 100")

    print("Você terá um número limitado de tentativas.\n")



def escolher_dificuldade():

    while True:

        print("Escolha a dificuldade:")

        print("  1 = Fácil   (10 tentativas)")

        print("  2 = Médio   ( 6 tentativas)")

        print("  3 = Difícil ( 4 tentativas)")

        try:

            opcao = input("→ Digite 1, 2 ou 3: ").strip()

            if opcao == "1":

                return 10, "Fácil"

            elif opcao == "2":

                return 6, "Médio"

            elif opcao == "3":

                return 4, "Difícil"

            else:

                print("Opção inválida. Digite 1, 2 ou 3.\n")

        except:

            print("Por favor, digite apenas o número 1, 2 ou 3.\n")



def dica_quente_frio(distancia):

    if distancia <= 5:

        return "🔥 PEGANDO FOGO! 🔥"

    elif distancia <= 10:

        return "🥵 Quente!"

    elif distancia <= 20:

        return "🙂 Morno"

    else:

        return "🥶 Frio"



def jogar():

    limpar_tela()

    exibir_boas_vindas()


    max_tentativas, dificuldade = escolher_dificuldade()

    numero_secreto = random.randint(1, 100)

    tentativas = 0

    pontos = 100

    palpites = []


    print(f"Dificuldade selecionada: {dificuldade} → {max_tentativas} tentativas\n")


    while tentativas < max_tentativas:

        tentativas += 1

        print(f"Tentativa {tentativas}/{max_tentativas}  |  Pontos: {pontos}")


        while True:

            entrada = input("Seu palpite → ").strip()

            if not entrada:

                print("Você não digitou nada. Digite um número.")

                continue

            try:

                palpite = int(entrada)

                if palpite < 1 or palpite > 100:

                    print("O número deve estar entre 1 e 100.")

                    continue

                break

            except ValueError:

                print("Entrada inválida. Digite apenas um número inteiro.")


        palpites.append(palpite)


        if palpite == numero_secreto:

            print("\n" + "═" * 60)

            print(f"  PARABÉNS! Você acertou na tentativa {tentativas}!")

            print(f"  O número era {numero_secreto}")

            print(f"  Pontuação final: {pontos} pontos")

            print("═" * 60 + "\n")

            return True, pontos


        # Dica quente/frio

        distancia = abs(palpite - numero_secreto)

        temperatura = dica_quente_frio(distancia)


        if palpite > numero_secreto:

            print(f"→ Muito alto   {temperatura}")

        else:

            print(f"→ Muito baixo  {temperatura}")


        # Perda de pontos (penalidade maior no início)

        perda = 18 if tentativas <= 2 else 15 if tentativas <= 5 else 12

        pontos = max(0, pontos - perda)

        print(f"−{perda} pontos   (restam {pontos})\n")


    # Derrota

    print("\n" + "═" * 60)

    print("               FIM DE JOGO – Tentativas esgotadas")

    print(f"               O número secreto era: {numero_secreto}")

    print("═" * 60 + "\n")

    return False, 0



def main():

    print("\n" * 2)

    print("JOGO DE ADIVINHAÇÃO 1 a 100\n")


    while True:

        venceu, pontuacao = jogar()


        # Mostrar histórico de palpites

        print("Palpites feitos:", " → ".join(map(str, palpites)) if palpites else "nenhum")


        # Perguntar se quer jogar novamente

        while True:

            resposta = input("\nQuer jogar novamente? (s/n): ").strip().lower()

            if resposta in ("s", "sim", "y", ""):

                break

            if resposta in ("n", "não", "nao", "no"):

                print("\nObrigado por jogar! Até a próxi
