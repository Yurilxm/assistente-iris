from src.iris import Iris

def main():
    print("\n" + "="*50)
    print("🧠 IRIS - ASSISTENTE DE NOTÍCIAS COM IA")
    print("="*50)
    print("Digite sua pergunta ou 'sair' para encerrar\n")
    print("💡 Dica: Pergunte sobre tecnologia, IA, economia ou esportes!\n")

    iris = Iris()

    while True:
        pergunta = input("Você: ")

        if pergunta.lower() == "sair":
            print("\nIris: Encerrando sistema. Até logo! 👋")
            break

        resposta = iris.responder(pergunta)
        print(f"\n🤖 Iris:\n{resposta}\n")
        print("-"*50)


if __name__ == "__main__":
    main()