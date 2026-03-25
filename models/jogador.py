class Jogador:
    def __init__(self, nome, rating):
        self.nome = nome
        self.rating = rating

    def __repr__(self):
        return f"{self.nome} ({self.rating})"