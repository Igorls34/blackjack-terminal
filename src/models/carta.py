class Carta:
    """Representa uma única carta do baralho com formatação visual."""
    
    def __init__(self, naipe: str, nome: str, valor: int):
        self.naipe = naipe
        self.nome = nome
        self.valor = valor

    def obter_simbolo(self) -> str:
        simbolos = {'Copas': '♥', 'Espadas': '♠', 'Ouros': '♦', 'Paus': '♣'}
        return simbolos.get(self.naipe, '')

    def obter_nome_curto(self) -> str:
        dicionario_nomes = {'Valete': 'J', 'Dama': 'Q', 'Rei': 'K', 'Ás': 'A'}
        return dicionario_nomes.get(self.nome, self.nome)

    def __str__(self) -> str:
        # Fica com este visual: [ A ♠ ] ou [ 10 ♥ ]
        return f"[ {self.obter_nome_curto()} {self.obter_simbolo()} ]"