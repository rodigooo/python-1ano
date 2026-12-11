import pandas
from os import path

class App:
    def __init__(self, csv_path):
        self.CAMPOS = ("nome", "plataforma", "ano", "género", "jogado", "nota")
        self.df = pandas.DataFrame(columns=self.CAMPOS)
        self.csv_path = csv_path
    def carregar_dados(self):
        if path.exists(self.csv_path):
            self.df = pandas.read_csv(self.csv_path)
        else:
            self.df.to_csv(self.csv_path, index=False)