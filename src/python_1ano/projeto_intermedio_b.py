import os
from datetime import datetime

# ---------------------------------------------------------------

csv_path = os.path.join(
    os.path.dirname(p=__file__),
    "dados.csv"
)

# ---------------------------------------------------------------

class App:
    """Classe responsável por gerir os dados do gestor de jogos."""
    
    def __init__(self, csv_path: str):
        self.SEPARADOR = "|"
        self.CAMPOS = ("nome", "plataforma", "ano", "género", "jogado", "nota")
        self.CSV_PATH = os.path.join(os.path.dirname(__file__), csv_path)
        self.dados = self.carregar_dados()
        
    def carregar_dados(self):
        """Carrega os dados do arquivo CSV e retorna uma lista de dicionários."""
        
        itens: list[dict] = []
        if not os.path.exists(path=self.CSV_PATH):
            return itens
        with open(file=self.CSV_PATH, mode="r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha:
                    continue
                partes = linha.split(sep=self.SEPARADOR)
                if len(partes) != len(self.CAMPOS):
                    continue
                item = dict(
                    zip(self.CAMPOS, partes)
                )
                itens.append(item)
        return itens
    
    def guardar_dados(self):
        """Guarda os dados em um arquivo CSV."""
        with open(file=self.CSV_PATH, mode="w", encoding="utf-8") as arquivo:
            for item in self.dados:
                linha = self.SEPARADOR.join(item[campo] for campo in self.CAMPOS)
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
    
def pedir_input(
    mensagem: str,
    error_mensagem: str = "Erro!",
    data: bool = False,
    plataforma: bool = False,
    pode_cancelar: bool = False,
    nota: bool = False
):
    error_mensagem += "\n" # Uma linha de espaço para ser mais fácil de ler
    
    if plataforma:
        return input(mensagem).strip() or "Outra" # "Outra" por defeito
    
    if data:
        while True:
            ano_str = input(mensagem).strip()
            if ano_str.isdigit() and 100 <= int(ano_str) <= datetime.now().year: # Verifica se o ano é valido
                return ano_str
            print(error_mensagem)
    
    if nota:
        while True:
            nota_str = int(input(mensagem))
            if 1 <= nota_str <= 10:
                return str(nota_str)
            print(error_mensagem)
    
    # Para os que são nenhum dos acima
    while True:
        entrada = input(mensagem).strip()
        if pode_cancelar and not entrada: # Se introduzir nada no título
            return None
        if entrada:
            return entrada
        print(error_mensagem)

# -------------------------------------------------------
    
def main() -> None:
    app = App(csv_path)
    while True:
        print("Bem-vindo ao GameVault!")
        print("O que você deseja fazer?")
        print("1 - Adicionar um novo jogo")
        print("2 - Procurar um jogo")
        print("3 - Editar um jogo")
        print("4 - Remover um jogo")
        match input("Escolha uma opção (1-4): "):
            case "1":
                nome = pedir_input(
                    mensagem="Qual é o nome do jogo: ",
                    error_mensagem="Introduz um nome válido!",
                    pode_cancelar=True
                )
                if nome is None:
                    print("Cancelado")
                    continue
                app.dados.append(
                    {
                        "nome": nome,
                        "plataforma": pedir_input(
                            mensagem="Qual é a plataforma: ",
                            plataforma=True
                        ),
                        "ano": pedir_input(
                            mensagem="Em que ano foi lançado: ",
                            error_mensagem="Introduz um ano válido!",
                            data=True
                        ),
                        "género": pedir_input(
                            mensagem="De que género é o jogo: ",
                            error_mensagem="Introduz algo"
                        ),
                        "jogado": pedir_input(
                            mensagem="Qual foi a última vez que jogaste: ",
                            error_mensagem="Introduz algo"
                        ),
                        "nota": pedir_input(
                            mensagem="Que nota dás ao jogo (1-10): ",
                            error_mensagem="Introduz uma nota válida!",
                            nota=True
                        )
                    }
                )
                app.guardar_dados()
                
            case "2":
                pesquisa = app.procurar_item(
                    termo=input("O que queres procurar: ")
                )
                if pesquisa is not None:
                    campos = ("nome", "plataforma", "ano", "género", "jogado", "nota")
                    cabecalhos = ("Nome", "Plataforma", "Ano", "Género", "Jogado", "Nota")
                    larguras = [
                        max(len(cabecalho), *(len(item[campo]) for item in pesquisa))
                        for campo, cabecalho in zip(campos, cabecalhos)
                    ]
                    print(" | ".join(
                        cabecalho.ljust(largura)
                        for cabecalho, largura in zip(cabecalhos, larguras)
                    ))
                    print("-+-".join("-" * largura for largura in larguras))
                    for item in pesquisa:
                        print(" | ".join(
                            item[campo].ljust(largura)
                            for campo, largura in zip(campos, larguras)
                        ))
                            
            
if __name__ == "__main__":
    main()