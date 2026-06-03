from src.knowledge_loader import KnowledgeLoader


class Iris:
    def __init__(self):
        self.loader = KnowledgeLoader()
        self.base_conhecimento = self.loader.load()

        # Mapa de intenções (sinônimos por categoria)
        self.intencoes = {
            "esportes": [
                "esporte", "esportes", "jogo", "jogos",
                "campeonato", "futebol", "partida", "time"
            ],
            "tecnologia": [
                "tecnologia", "ia", "python", "software",
                "automação", "programação", "sistema"
            ],
            "economia": [
                "economia", "mercado", "dinheiro",
                "bolsa", "financeiro", "investimento"
            ]
        }

    # -----------------------------
    # IDENTIFICA A CATEGORIA
    # -----------------------------
    def identificar_categoria(self, pergunta: str):
        pergunta = pergunta.lower()

        for categoria, palavras in self.intencoes.items():
            for palavra in palavras:
                if palavra in pergunta:
                    return categoria

        return None

    # -----------------------------
    # EXTRAI PALAVRAS-CHAVE DA PERGUNTA
    # -----------------------------
    def extrair_palavras_chave(self, pergunta: str):
        """Extrai palavras importantes da pergunta"""
        # Remove palavras muito comuns
        palavras_ignorar = ['qual', 'é', 'a', 'o', 'como', 'que', 
                           'melhor', 'atualmente', 'sobre', 'para']
        
        palavras = pergunta.lower().split()
        return [p for p in palavras if p not in palavras_ignorar and len(p) > 2]

    # -----------------------------
    # RESPOSTA PRINCIPAL (MELHORADA)
    # -----------------------------
    def responder(self, pergunta: str) -> str:
        pergunta = pergunta.lower()
        categoria = self.identificar_categoria(pergunta)

        if categoria:
            # Busca por categoria E palavras-chave
            palavras_chave = self.extrair_palavras_chave(pergunta)
            return self.buscar_noticias(categoria, palavras_chave)

        return (
            "\n🤖 Iris não encontrou informações suficientes na base de conhecimento.\n\n"
            "📌 Tente perguntar sobre:\n"
            "- Tecnologia\n"
            "- Economia\n"
            "- Esportes\n"
        )

    # -----------------------------
    # BUSCA INTELIGENTE (NOVA FUNÇÃO)
    # -----------------------------
    def buscar_noticias(self, categoria: str, palavras_chave: list) -> str:
        """Busca notícias da categoria, priorizando palavras-chave"""
        blocos = self.base_conhecimento.split("---")
        
        resultados_relevantes = []
        resultados_normais = []

        for bloco in blocos:
            if categoria.lower() in bloco.lower():
                # Verifica relevância pelas palavras-chave
                relevancia = 0
                for palavra in palavras_chave:
                    if palavra in bloco.lower():
                        relevancia += 1
                
                if relevancia > 0:
                    resultados_relevantes.append((relevancia, bloco.strip()))
                else:
                    resultados_normais.append(bloco.strip())

        # Ordena por relevância (mais relevante primeiro)
        resultados_relevantes.sort(key=lambda x: x[0], reverse=True)
        
        # Combina: relevantes primeiro, depois normais
        todos_resultados = [r[1] for r in resultados_relevantes] + resultados_normais

        if not todos_resultados:
            return f"Não encontrei notícias sobre {categoria}."

        # Monta resposta
        resposta = f"\n📰 Aqui estão as principais notícias de {categoria.capitalize()}:\n"
        resposta += "=" * 50 + "\n"

        # Mostra no máximo 3 notícias para não ficar longo
        for r in todos_resultados[:3]:
            resposta += f"{r}\n\n"

        return resposta