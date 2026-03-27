import random
from .carta import Carta

class Baralho:
    """Gerencia a criação, embaralhamento e distribuição de 52 cartas."""
    
    def __init__(self):
        self.cartas: list[Carta] = []
        self._construir()

    def _construir(self) -> None:
        naipes = ['Copas', 'Espadas', 'Ouros', 'Paus']
        valores = {
            '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, 
            '8': 8, '9': 9, '10': 10, 
            'Valete': 10, 'Dama': 10, 'Rei': 10, 'Ás': 11
        }
        
        # O número 6 representa a quantidade de baralhos no "Shoe" do cassino
        quantidade_baralhos = 6 
        
        for _ in range(quantidade_baralhos):
            for naipe in naipes:
                for nome, valor in valores.items():
                    self.cartas.append(Carta(naipe, nome, valor))
                    
    def embaralhar(self) -> None:
        """Mistura as cartas do baralho de forma aleatória."""
        random.shuffle(self.cartas)

    def comprar_carta(self) -> Carta:
        """Remove e retorna a carta do topo do baralho."""
        # pop() remove e retorna o último elemento da lista
        return self.cartas.pop()