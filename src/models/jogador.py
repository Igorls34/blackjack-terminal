from .mao import Mao

class Jogador:
    """Representa o participante humano do jogo, gerenciando seu saldo e mão."""
    
    def __init__(self, saldo_inicial: int = 1000):
        self.saldo = saldo_inicial
        self.mao = Mao()
        self.aposta_atual = 0

    def fazer_aposta(self, valor: int) -> bool:
        """Deduz o valor do saldo se houver fundos suficientes."""
        if 0 < valor <= self.saldo:
            self.aposta_atual = valor
            self.saldo -= valor
            return True
        return False

    def receber_pagamento(self, multiplicador: float) -> None:
        """Adiciona o prêmio ao saldo (ex: 2.0 para vitória comum, 2.5 para Blackjack)."""
        self.saldo += int(self.aposta_atual * multiplicador)
        self.aposta_atual = 0

    def devolver_aposta(self) -> None:
        """Devolve o valor apostado em caso de empate."""
        self.saldo += self.aposta_atual
        self.aposta_atual = 0

    def limpar_para_nova_rodada(self) -> None:
        """Reseta a mão e a aposta para o início da rodada."""
        self.mao.limpar_mao()
        self.aposta_atual = 0
