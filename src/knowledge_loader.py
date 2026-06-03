class KnowledgeLoader:
    def __init__(self, file_path="data/noticias.md"):
        self.file_path = file_path

    def load(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return file.read()
        except FileNotFoundError:
            return "Erro: base de conhecimento não encontrada."