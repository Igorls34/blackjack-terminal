from src.models.baralho import Baralho
from src.models.mao import Mao
from src.models.jogador import Jogador
from src.models.carta import Carta

class MotorJogo:
    """Controla o fluxo da partida, turnos, regras de vitória e o 'Shoe' persistente."""

    def __init__(self):
        self.baralho: Baralho = Baralho()
        self.baralho.embaralhar()
        self.jogador: Jogador = Jogador()
        self.mao_dealer: Mao = Mao()

    def preparar_rodada(self, valor_aposta: int) -> None:
        """Prepara a mesa e as mãos. Só reembaralha se o baralho estiver baixo."""
        # Se restarem menos de 1/4 das cartas, criamos um novo 'Shoe'
        if len(self.baralho.cartas) < 78:  # 78 cartas = 25% de 312 (6 baralhos)
            self.baralho = Baralho()
            self.baralho.embaralhar()
        
        self.jogador.limpar_para_nova_rodada()
        self.jogador.fazer_aposta(valor_aposta)
        self.mao_dealer.limpar_mao()

        # Distribuição inicial
        for _ in range(2):
            self.jogador.mao.adicionar_carta(self.baralho.comprar_carta())
            self.mao_dealer.adicionar_carta(self.baralho.comprar_carta())

    def verificar_blackjack_natural(self) -> str:
        """Verifica se alguém tem 21 logo na distribuição inicial."""
        pj = self.jogador.mao.valor == 21
        pd = self.mao_dealer.valor == 21

        if pj and pd:
            self.jogador.devolver_aposta()
            return "Empate! Ambos têm Blackjack! 🤝"
        elif pj:
            self.jogador.receber_pagamento(2.5) # Pagamento 3:2
            return "BLACKJACK! Você venceu com as duas primeiras cartas! 🏆"
        elif pd:
            return "BLACKJACK DO DEALER! A Banca levou esta rodada. 💸"
        return ""

    def comprar_carta_jogador(self) -> None:
        self.jogador.mao.adicionar_carta(self.baralho.comprar_carta())

    def dobrar_aposta(self) -> None:
        """Dobra a aposta atual e compra a única carta permitida."""
        # O valor extra já é descontado pelo Jogador
        extra = self.jogador.aposta_atual
        self.jogador.saldo -= extra
        self.jogador.aposta_atual += extra
        self.comprar_carta_jogador()

    def turno_dealer(self) -> list[Carta]:
        """
        Executa a lógica 'Soft 17' do Dealer.
        Retorna as cartas compradas para que a interface as anime.
        """
        cartas_novas = []
        while self.mao_dealer.valor < 17:
            carta = self.baralho.comprar_carta()
            self.mao_dealer.adicionar_carta(carta)
            cartas_novas.append(carta)
        return cartas_novas

    def determinar_vencedor(self) -> str:
        """Compara pontuações e encerra financeiramente a rodada."""
        pj = self.jogador.mao.valor
        pd = self.mao_dealer.valor

        if pj > 21:
            return "Você estourou! O Dealer levou suas fichas. 💸"
        
        if pd > 21:
            self.jogador.receber_pagamento(2.0)
            return "O Dealer estourou! Você DOBROU sua aposta! 💰"
        
        if pj > pd:
            self.jogador.receber_pagamento(2.0)
            return "Você venceu a banca! Ganhou as fichas! 💰"
        elif pd > pj:
            return "A Banca venceu. Você perdeu as fichas. 💸"
        else:
            self.jogador.devolver_aposta()
            return "Empate! Suas fichas foram devolvidas. 🤝"
