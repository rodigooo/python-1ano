import os

SEPARADOR = "|"

class App:
    """Classe responsável por gerenciar os dados do gerenciador de jogos."""
    
    def __init__(self, csv_path: str):
        self.CAMPOS = ("nome", "plataforma", "ano", "género", "jogado", "nota")
        self.CSV_PATH = os.path.join(os.path.dirname(__file__), csv_path)
        self.dados = self.carregar_dados()
        
    def carregar_dados(self):
        """Carrega os dados do arquivo CSV e retorna uma lista de dicionários."""
        
        itens = []
        if not os.path.exists(self.CSV_PATH):
            return itens
        with open(self.CSV_PATH, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha:
                    continue
                partes = linha.split(SEPARADOR)
                if len(partes) != len(self.CAMPOS):
                    continue
                item = dict(
                    zip(self.CAMPOS, partes)
                )
                itens.append(item)
        return itens
    
    def guardar_dados(self):
        """Guarda os dados em um arquivo CSV."""
        with open(self.CSV_PATH, "w", encoding="utf-8") as arquivo:
            for item in self.dados:
                linha = SEPARADOR.join(item[campo] for campo in self.CAMPOS)
                arquivo.write(linha + "\n")
                
    def criar_item(self, item: dict):
        """Cria um novo item e o adiciona à lista de dados."""
        
        if not isinstance(item, dict):
            raise TypeError("O item deve ser um dicionário.")
        
        if not all(campo in item for campo in self.CAMPOS):
            raise ValueError("O item deve conter todos os campos.")
        
        self.dados.append(item)
        
    def procurar_item(self, termo: str):
        """Procura um item pelo nome e retorna o dicionário correspondente."""
        
        termo = termo.lower()
        for item in self.dados:
            if termo in item["nome"].lower():
                return [item for item in self.dados
                        if termo in item["nome"].lower()
                        or termo in item["género"].lower()
                        or termo in item["plataforma"].lower()
                ]
        return None