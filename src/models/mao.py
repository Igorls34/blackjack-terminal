from .carta import Carta

class Mao:
    """Gerencia as cartas na mão de um participante e calcula a pontuação."""
    
    def __init__(self):
        self.cartas: list[Carta] = []
        self.valor: int = 0
        self.ases: int = 0

    def adicionar_carta(self, carta: Carta) -> None:
        """Adiciona uma carta à mão e recalcula o valor total."""
        self.cartas.append(carta)
        self.valor += carta.valor
        
        if carta.nome == 'Ás':
            self.ases += 1
        
        self._ajustar_para_as()

    def _ajustar_para_as(self) -> None:
        """Lógica dinâmica: Se estourar 21 e tiver um Ás, o valor do Ás cai de 11 para 1."""
        while self.valor > 21 and self.ases > 0:
            self.valor -= 10
            self.ases -= 1
            
    def limpar_mao(self) -> None:
        """Prepara a mão para uma nova rodada."""
        self.cartas = []
        self.valor = 0
        self.ases = 0