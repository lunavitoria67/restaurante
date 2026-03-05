from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.avaliacao import Avaliacao

class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self.categoria = categoria.upper()
        self.cardapio = []
        self.avaliacao = []
        self.ativo = False  # começa desativado
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

    @classmethod
    def listar_restaurantes(cls):
        print(f'{"Nome do restaurante".ljust(25)} | {"Categoria".ljust(25)} | {"Avaliação".ljust(15)} | {"Status"}')
        for i in cls.restaurantes:
            status = "Ativado" if i.ativo else "Desativado"
            print(f'{i.nome.ljust(25)} | {i.categoria.ljust(25)} | {str(i.media_avaliacao).ljust(15)} | {status}')

    def alternar_estado(self):
        self.ativo = not self.ativo

    def receber_avaliacao(self, cliente, nota):
        if 0 < nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self.avaliacao.append(avaliacao)

    @property
    def media_avaliacao(self):
        if not self.avaliacao:
            return 0.0

        soma_das_notas = 0
        for i in self.avaliacao:
            soma_das_notas += i.nota

        media = round(soma_das_notas / len(self.avaliacao), 1)
        return media

    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self.cardapio.append(item)

    def exibir_cardapio(self):
        print(f'\nCardápio do {self.nome}\n')
        for item in self.cardapio:
            print(f'{item.nome} - R$ {item.preco}')






