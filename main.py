import json
from models.jogador import Jogador
from models.selecao import Selecao

def criar_selecao(nome, dados):
    ataque = [Jogador(j["nome"], j["rating"]) for j in dados["ataque"]]
    meio = [Jogador(j["nome"], j["rating"]) for j in dados["meio"]]
    defesa = [Jogador(j["nome"], j["rating"]) for j in dados["defesa"]]

    return Selecao(nome, ataque, meio, defesa)


with open("data/selecoes.json", "r", encoding="utf-8") as f:
    dados = json.load(f)

selecoes = {}

for nome, info in dados.items():
    selecoes[nome] = criar_selecao(nome, info)


brasil = selecoes["brasil"]
franca = selecoes["franca"]


forca_brasil = brasil.forca()
forca_franca = franca.forca()

chance_brasil = forca_brasil / (forca_brasil + forca_franca)
chance_franca = 1 - chance_brasil

print(f"{brasil.nome}: {chance_brasil*100:.2f}%")
print(f"{franca.nome}: {chance_franca*100:.2f}%")