import requests

class ColetorSofaScore:

    def __init__(self):
        self.base_url = "https://www.sofascore.com/api/v1"

    def pegar_jogadores(self, offset=0):
        url = f"{self.base_url}/unique-tournament/1/season/56953/statistics?limit=100&offset={offset}&order=-rating&accumulation=total&group=summary"

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            "Accept": "application/json",
            "Referer": "https://www.sofascore.com/",
            "Connection": "keep-alive"
        }

        response = requests.get(url, headers=headers)

        print("Status:", response.status_code)  # debug

        if response.status_code != 200:
            return []

        data = response.json()

        jogadores = []

        for player in data["results"]:
            jogadores.append({
                "nome": player["player"]["name"],
                "rating": player.get("rating", 0),
                "posicao": player["player"]["position"]
            })

        return jogadores