import random
import sys
import time

vida = 3
culpa = 0
pistas = 0

inventario = {
    "sal": 1,
    "ferro": 0,
    "ritual": False,
    "espelhos_quebrados": 0
}

RESET = "\033[0m"
BLUE = "\033[34m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
ORANGE = "\033[33;1m"
RED = "\033[31m"


def digitar(texto, delay=0.02):
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print("")


def fala(personagem, texto):
    personagem_lower = personagem.lower()
    if personagem_lower == "dean":
        cor = BLUE
        delay = 0.010
    elif personagem_lower == "sam":
        cor = GREEN
        delay = 0.010
    elif personagem_lower == "adolescente":
        cor = YELLOW
        delay = 0.015
    elif personagem_lower == "adolescente2":
        cor = ORANGE
        delay = 0.015
    elif personagem_lower == "testemunha":
        cor = YELLOW
        delay = 0.020
    elif personagem_lower == "entidade":
        cor = RED
        delay = 0.050
    else:
        cor = RESET
        delay = 0.020
    digitar(f"{cor}{texto}{RESET}", delay=delay)


def morrer(motivo):
    print(f"\n💀 MORTE: {motivo}")
    sys.exit()

def pausa():
    input("\n(pressione ENTER para continuar)\n")
# ===============================================
# ABERTURA (IGUAL EPISÓDIO, MAIS DETALHADO)
# ===============================================
def abertura():
    print("\n🌧️ NOITE - CASA SUBURBANA")
    pausa()

    print("Um grupo de adolescentes ri dentro de um banheiro.")
    print("A luz está fraca. O espelho embaçado.")
    pausa()

    fala("adolescente", '"Vai, fala logo..."')
    fala("adolescente2", '"Bloody Mary não existe."')
    pausa()

    print('\nEles começam:')
    fala("adolescente", '"Bloody Mary... Bloody Mary..."')
    pausa()

    print("Um deles olha fixamente para o espelho.")
    print("O sorriso dele desaparece.")
    pausa()

    print("O reflexo não acompanha.")
    pausa()

    print("Algo aparece atrás dele.")
    pausa()

    print("Seus olhos começam a sangrar.")
    pausa()

    print("ELE CAI NO CHÃO - MORTO.")
    pausa()
# ===============================================
# CHEGADA (SAM E DEAN MELHOR DESENVOLVIDOS)
# ===============================================
def chegada():
    print("\n🚗 ESTRADA - DIA")

    print("\nVocê está no carro com Sam e Dean Winchester.")
    pausa()

    fala("Dean", '\nDean: "Me diz que não é mais uma dessas lendas urbanas."')
    fala("Sam", 'Sam: "Duas mortes iguais. Isso não é coincidência."')
    pausa()

    fala("Dean", 'Dean: "Espelhos. Eu odeio espelhos."')
    pausa()
# ===============================================
# INVESTIGAÇÃO 1 (CASA)
# ===============================================
def casa_vitima():
    global pistas, culpa

    print("\n🏠 CASA DA VÍTIMA")
    pausa()

    print("O banheiro ainda está intacto.")
    print("Espelho rachado.")
    pausa()

    print("Sam examina o local.")
    fala("Sam", 'Sam: "Nenhum sinal de invasão..."')
    pausa()

    fala("Dean", 'Dean: "Então o assassino não precisou entrar."')
    pausa()

    print("\nO que você faz?")
    print("1 - Examinar o espelho")
    print("2 - Procurar no quarto da vítima")
    print("3 - Ignorar e sair")

    escolha = input("Escolha: ")

    if escolha == "1":
        pistas += 1
        print("\nVocê encara o espelho.")
        print("Por um segundo, seu reflexo atrasa.")
        pausa()

    elif escolha == "2":
        pistas += 1
        print("\nVocê encontra um diário.")
        print("A vítima escondia algo...")
        culpa += 1
        pausa()

    else:
        print("\nDean te encara.")
        print('"A gente precisa dessas respostas."')
        culpa += 1
        pausa()
# ===============================================
# INVESTIGAÇÃO 2 (TESTEMUNHAS)
# ===============================================
def testemunha ():
    global pistas, culpa

    print("\n🕵🏻 VOCÊS ENCONTRAM UMA TESTEMUNHA")
    pausa()

    print("Ela está nervosa.")
    print('"Foi só uma brincadeira..."')
    pausa()

    print("\nComo você reage?")
    print("1 - Pressionar")
    print("2 - Acalmar")
    print("3 - Ignorar")

    escolha = input("Escolha: ")

    if escolha == "1":
        pistas += 1
        print("\nEla cede.")
        fala("testemunha", '"A gente falou Bloody Mary..."')
        pausa()

    elif escolha == "2":
        print("\nEla relaxa, mas não fala muito.")
        pausa()

    else:
        culpa += 1
        print("\nVocê perde uma informação importante.")
        pausa()
# ===============================================
# DESCOBERTA REAL (COM BASE NO EP)
# ===============================================
def descoberta ():
    global pistas

    print("Sam está pesquisando.")
    pausa()

    if pistas >= 2:
        fala("Sam", 'Sam: "Achei. Bloody Mary..."')
        fala("Sam", '"Ela mata quem guarda culpa."')
        pausa()

        fala("Dean", 'Dean: "Então é um julgamento sobrenatural."')
        inventario["ritual"] = True

    else:
        print("Vocês não têm informações suficientes.")
        morrer("Faltou investigação")
# ===============================================
# ATAQUE NO MOTEL (PRIMEIRO CONTATO REAL)
# ===============================================
def ataque_motel():
    global vida, culpa

    print("\n🏩 MOTEL - MADRUGADA")
    pausa()

    print("Você acorda com algum barulho.")
    print("Algo... vindo do banheiro.")

    print("A luz está piscando.")
    print("O espelho está rachando sozinho.")
    pausa()

    print("\nUma voz sussurra:")
    fala("entidade", '"Você lembra do que fez?"')
    pausa()

    print("\nO que você faz?")
    print("1 - Entrar no banheiro")
    print("2 - Chamar Sam e Dean")
    print("3 - Fugir do quarto")
    
    escolha = input("Escolha: ")

    if escolha == "1":
        print("\nVocê entra sozinho.")
        pausa()
        confronto_espelho()

    elif escolha == "2":
        print("\nDean entra primeiro.")
        fala("Dean", 'Dean: "Sempre sobra pra mim..."')
        pausa()

        if random.randint(1,2) == 1:
            print("\nA entidade ataca rápido!")
            vida -= 1
            print(f"Você foi atingido! Vida {vida}")
            if vida <= 0:
                morrer("Morto no primeiro ataque")
        else:
            print("\nVocês conseguem recuar.")
            pausa()

    elif escolha == "3":
        print("\nVocê corre.")
        print("Mas vê seu reflexo em todos os espelhos do corredor.")
        morrer("Ela te pegou nos reflexos")
# ===============================================
# CONFRONTO DIRETO (SEM CONTROLE TOTAL)
# ===============================================
def confronto_espelho():
    global vida, culpa
    print("\n👁️ Você encara o espelho.")

    print("\nSeu reflexo... não é você.")

    print("\nVocê esconde isso até de si mesmo...")
    pausa()

    print("\nEla aparece atrás de você.")

    while True:
        print("\n1 - Usar sal")
        print("2 - Encarar ela")
        print("3 - Quebrar o espelho")

        escolha = input("Escolha: ")

        if escolha == "1":
            if inventario["sal"] > 0:
                print("\nVocê joga sal!")
                print("Ela grita e recua!")
                inventario["sal"] -= 1
                break
            else:
                print("\nSem sal!")

        elif escolha == "2":
            print("\nVocê encara ela.")
            if culpa >= 2:
                morrer("Sua culpa te condenou")
            else:
                print("Ela hesita...")
                break
        elif escolha == "3":
            print("\nVocê quebra o espelho!")
            inventario["espelhos_quebrados"] += 1
            break
        else:
            morrer("Hesitação fatal")
# ===============================================
# INVESTIGAÇÃO AVANÇADA
# ===============================================
def investigacao_final():
    global pistas

    print("\n📍 VOCÊS INVESTIGAM O PASSADO DA MARY")
    pausa()

    print("Sam encontra registros antigos.")
    pausa()

    fala("Sam", 'Sam: "Ela não era só uma lenda."')
    fala("Sam", 'Sam: "Ela matou alguém... e foi morta depois."')
    pausa()

    print("\nDean olha sério:")
    fala("Dean", 'Dean: "Ela está presa entre culpa e vingança."')
    pausa()

    print("\nO que você faz?")
    print("1 - Procurar o corpo dela")
    print("2 - Procurar onde ela morreu")
    print("3 - Ignorar e tentar ritual direto")

    escolha = input("Escolha: ")

    if escolha == "1":
        pistas += 2
        print("\nVocê encontra os restos mortais.")
        print("Isso fortalece o ritual.")

    elif escolha == "2":
        pistas += 1
        print("\nVocê encontra o local da morte.")
        print("Ajuda, mas não é o suficiente.")

    else:
        print("\nVocê está indo despreparado...")
# ===============================================
# RITUAL COMPLETO (DECISÃO)
# ===============================================
def ritual_final():
    global culpa

    print("\n🩸 NOITE - CONFRONTO FINAL")
    pausa()

    print("Todos os espelhos ao redor começam a rachar.")
    pausa()

    print("Ela aparece. Muito mais forte.")
    pausa()

    fala("entidade", '\n"Você também tem culpa..."')
    pausa()

    print("\n1 - Fazer o ritual corretamente")
    print("2 - Improvisar")
    print("3 - Fugir")

    escolha = input("Escolha: ")

    if escolha == "1":
        if pistas >= 2 and inventario["ritual"]:
            if culpa >= 2:
                print("\nO ritual funciona...")
                print("Mas ela te leva junto.")
                print("Sacríficio pela culpa")

            else:
                print("\nEla grita.")
                print("E desaparece completamente.")
                print("\n🏁 FINAL: Você derrotou Bloody Mary")
        else:
            morrer("Ritual incompleto")

    elif escolha == "2":
        print("\nVocê tenta improvisar...")
        morrer("Erro fatal no ritual")

    else:
        morrer("Você não pode fugir dela")
# ===============================================
# ATUALIZA O JOGO
# ===============================================
def jogo():
    abertura()
    chegada()
    casa_vitima()
    testemunha()
    descoberta()
    ataque_motel()
    investigacao_final()
    ritual_final()

jogo()