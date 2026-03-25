from models.jogador import Jogador

class Selecao:
    def __init__(self, nome, ataque, meio, defesa):
        self.nome = nome
        self.ataque = ataque
        self.meio = meio
        self.defesa = defesa

    def media(self, jogadores):
        return sum(j.rating for j in jogadores) / len(jogadores)

    def media_ataque(self):
        return self.media(self.ataque)

    def media_meio(self):
        return self.media(self.meio)

    def media_defesa(self):
        return self.media(self.defesa)

    def forca(self):
        ataque = self.media_ataque()
        meio = self.media_meio()
        defesa = self.media_defesa()

        forca = (ataque * 0.4) + (meio * 0.35) + (defesa * 0.25)

        return forca
    
    def comparar_setores(self, outra):
        return {
            "ataque": (self.media_ataque(), outra.media_ataque()),
            "meio": (self.media_meio(), outra.media_meio()),
            "defesa": (self.media_defesa(), outra.media_defesa())
        }