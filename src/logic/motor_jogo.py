from src.models.baralho import Baralho
from src.models.mao import Mao

class MotorJogo:
    """Controla o fluxo da partida, turnos, regras de vitória e sistema de apostas."""

    def __init__(self):
        self.baralho: Baralho = Baralho()
        self.mao_jogador: Mao = Mao()
        self.mao_dealer: Mao = Mao()
        self.saldo: int = 1000  # Saldo inicial do jogador
        self.aposta_atual: int = 0

    def preparar_rodada(self, valor_aposta: int) -> None:
        """Prepara a mesa e desconta a aposta do saldo."""
        self.aposta_atual = valor_aposta
        self.saldo -= valor_aposta
        
        self.mao_jogador.limpar_mao()
        self.mao_dealer.limpar_mao()
        
        self.baralho = Baralho()
        self.baralho.embaralhar()

        for _ in range(2):
            self.mao_jogador.adicionar_carta(self.baralho.comprar_carta())
            self.mao_dealer.adicionar_carta(self.baralho.comprar_carta())

    def comprar_carta_jogador(self) -> None:
        carta = self.baralho.comprar_carta()
        self.mao_jogador.adicionar_carta(carta)

    def dobrar_aposta(self) -> None:
        """Dobra a aposta atual descontando do saldo e compra a única carta permitida."""
        self.saldo -= self.aposta_atual
        self.aposta_atual *= 2
        self.comprar_carta_jogador()

    def jogador_estourou(self) -> bool:
        return self.mao_jogador.valor > 21
    
    def comprar_carta_dealer(self) -> None:
        """Adiciona apenas uma carta à mão do dealer."""
        carta = self.baralho.comprar_carta()
        self.mao_dealer.adicionar_carta(carta)

    def determinar_vencedor(self) -> str:
        """Compara pontuações, ajusta o saldo e retorna o resultado."""
        pj = self.mao_jogador.valor
        pd = self.mao_dealer.valor

        if pj > 21:
            return "Você estourou! O Dealer levou suas fichas. 💸"
        elif pd > 21:
            self.saldo += self.aposta_atual * 2
            return "O Dealer estourou! Você DOBROU sua aposta! 💰"
        elif pj > pd:
            self.saldo += self.aposta_atual * 2
            return "Você venceu a banca! Ganhou as fichas! 💰"
        elif pd > pj:
            return "A Banca venceu. Você perdeu as fichas. 💸"
        else:
            self.saldo += self.aposta_atual
            return "Empate! Suas fichas foram devolvidas. 🤝"