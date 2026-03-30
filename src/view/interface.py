import os
import time
import sys
from src.logic.motor_jogo import MotorJogo

class InterfaceTerminal:
    """Gerencia a exibição visual do jogo no terminal com foco em imersão e UX."""

    # Paleta de Cores ANSI
    VERDE = '\033[92m'
    AMARELO = '\033[93m'
    VERMELHO = '\033[91m'
    AZUL = '\033[94m'
    CIANO = '\033[96m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

    def __init__(self):
        self.motor = MotorJogo()

    def digitar(self, texto: str, cor: str = RESET, velocidade: float = 0.015) -> None:
        """Digita texto com suporte a cores."""
        sys.stdout.write(cor)
        for char in texto:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(velocidade)
        sys.stdout.write(self.RESET + "\n")

    def desenhar_cartas(self, cartas: list, ocultar_primeira: bool = False) -> None:
        linhas = ["", "", "", "", ""]
        for i, carta in enumerate(cartas):
            if ocultar_primeira and i == 0:
                linhas[0] += "┌─────────┐  "
                linhas[1] += f"│ {self.AZUL}░░░░░░░{self.RESET} │  "
                linhas[2] += f"│ {self.AZUL}░ CAS ░{self.RESET} │  "
                linhas[3] += f"│ {self.AZUL}░░░░░░░{self.RESET} │  "
                linhas[4] += "└─────────┘  "
            else:
                n = carta.obter_nome_curto().ljust(2)
                s = carta.obter_simbolo()
                n_inv = carta.obter_nome_curto().rjust(2)
                
                cor_carta = self.VERMELHO if carta.naipe in ['Copas', 'Ouros'] else self.RESET
                
                linhas[0] += "┌─────────┐  "
                linhas[1] += f"│ {cor_carta}{n}{self.RESET}      │  "
                linhas[2] += f"│    {cor_carta}{s}{self.RESET}    │  "
                linhas[3] += f"│      {cor_carta}{n_inv}{self.RESET} │  "
                linhas[4] += "└─────────┘  "

        for linha in linhas:
            print(f"  {linha}")

    def exibir_banner_resultado(self, tipo: str) -> None:
        """Exibe banners ASCII impactantes para o fim da rodada."""
        banners = {
            "vitoria": (self.VERDE, """
    __     ______  _    _  __          _______ _   _ 
    \\ \\   / / __ \\| |  | | \\ \\        / /_   _| \\ | |
     \\ \\_/ / |  | | |  | |  \\ \\  /\\  / /  | | |  \\| |
      \\   /| |  | | |  | |   \\ \\/  \\/ /   | | | . ` |
       | | | |__| | |__| |    \\  /\\  /   _| |_| |\\  |
       |_|  \\____/ \\____/      \\/  \\/   |_____|_| \\_|
            """),
            "derrota": (self.VERMELHO, """
     _____   ______   _____    _____     ____   _    _  _______ 
    |  __ \\ |  ____| |  __ \\  |  __ \\   / __ \\ | |  | ||__   __|
    | |__) || |__    | |__) | | |  | | | |  | || |  | |   | |   
    |  ___/ |  __|   |  _  /  | |  | | | |  | || |  | |   | |   
    | |     | |____  | | \\ \\  | |__| | | |__| || |__| |   | |   
    |_|     |______| |_|  \\_\\ |_____/   \\____/  \\____/    |_|   
            """),
            "empate": (self.AMARELO, """
     _____   _    _   _____   _    _ 
    |  __ \\ | |  | | / ____| | |  | |
    | |__) || |  | || (___   | |__| |
    |  ___/ | |  | | \\___ \\  |  __  |
    | |     | |__| | ____) | | |  | |
    |_|      \\____/ |_____/  |_|  |_|
            """),
            "blackjack": (self.CIANO, """
     ____   _          _    _____  _  __     _    _____  _  __
    |  _ \\ | |        / \\  / ____|| |/ /    | |  / ____|| |/ /
    | |_) || |       / _ \\| |     | ' /     | | | |     | ' / 
    |  _ < | |      / ___ \\ |     |  <  _   | | | |     |  <  
    | |_) || |____ / /   \\ \\ |____ | . \\| |__| | | |____ | . \\ 
    |____/ |______/_/     \\_\\_____||_|\\_\\\\____/   \\_____||_|\\_\\
            """)
        }
        cor, arte = banners.get(tipo, (self.RESET, ""))
        print(cor + arte + self.RESET)

    def mostrar_indicador_baralho(self) -> None:
        """Mostra visualmente o estado do Shoe (6 baralhos)."""
        total_cartas = 312
        restantes = len(self.motor.baralho.cartas)
        percentual = (restantes / total_cartas) * 100
        barras = int(percentual / 5)
        
        cor_shoe = self.VERDE if percentual > 50 else self.AMARELO if percentual > 25 else self.VERMELHO
        
        sys.stdout.write(f"  {self.BOLD}BARALHO:{self.RESET} [")
        sys.stdout.write(f"{cor_shoe}{'|' * barras}{self.RESET}{'.' * (20 - barras)}")
        sys.stdout.write(f"] {int(percentual)}% de carga\n")

    def limpar_tela(self) -> None:
        os.system('cls' if os.name == 'nt' else 'clear')

    def exibir_cabecalho(self) -> None:
        self.limpar_tela()
        print(f"{self.AMARELO}" + "=" * 65 + f"{self.RESET}")
        print(f"{self.BOLD} ♠  ♥  ♦  ♣   {self.CIANO}GRAND CASSINO IGORDEV - 21{self.RESET}{self.BOLD}   ♣  ♦  ♥  ♠{self.RESET}")
        print(f"{self.AMARELO}" + "=" * 65 + f"{self.RESET}")

    def menu_principal(self) -> None:
        while True:
            self.exibir_cabecalho()
            print(f"\n  💰 SALDO ATUAL: {self.VERDE}${self.motor.jogador.saldo}{self.RESET}")
            self.mostrar_indicador_baralho()
            
            print(f"\n  {self.BOLD}[ 1 ]{self.RESET} Jogar Nova Partida")
            print(f"  {self.BOLD}[ 2 ]{self.RESET} Ler as Regras")
            print(f"  {self.BOLD}[ 3 ]{self.RESET} Sair do Jogo")
            
            opcao = input(f"\n  {self.BOLD}👉 Escolha uma opção:{self.RESET} ").strip()
            
            if opcao == '1':
                if self.motor.jogador.saldo <= 0:
                    self.digitar("\n  ❌ Você faliu! O Cassino te expulsou.", self.VERMELHO)
                    time.sleep(2)
                    break
                self.iniciar_jogo()
            elif opcao == '2':
                self.mostrar_regras()
            elif opcao == '3':
                self.digitar("\n  Encerrando o sistema... Até a próxima! 👋\n", self.AZUL)
                break

    def mostrar_regras(self) -> None:
        self.exibir_cabecalho()
        print(f"\n  {self.BOLD}--- REGRAS DO 21 ---{self.RESET}\n")
        regras = [
            "• Tente somar mais pontos que o Dealer sem passar de 21.",
            "• Valete (J), Dama (Q) e Rei (K) valem 10 pontos.",
            "• O Ás (A) vale 1 ou 11 pontos automaticamente.",
            "• O Dealer para obrigatoriamente no 17.",
            "• BLACKJACK (21 natural) paga 3:2 (Ganho extra!).",
            "• O baralho contém 6 decks (312 cartas) reembaralhados aos 25%."
        ]
        for regra in regras:
            self.digitar(f"  {regra}", self.RESET, 0.005)
        input(f"\n  {self.AMARELO}Pressione ENTER para voltar...{self.RESET}")

    def mostrar_mesa(self, fim_de_jogo: bool = False) -> None:
        self.exibir_cabecalho()
        
        # Status Bar superior
        saldo_formatado = f"{self.VERDE}${self.motor.jogador.saldo}{self.RESET}"
        aposta_formatada = f"{self.AMARELO}${self.motor.jogador.aposta_atual}{self.RESET}"
        print(f"  💰 Saldo: {saldo_formatado}  |  💵 Aposta: {aposta_formatada}")
        self.mostrar_indicador_baralho()
        print(f"{self.AMARELO}" + "-" * 65 + f"{self.RESET}")
        
        # Mão do Dealer
        print(f"\n  🤖 {self.BOLD}DEALER (Banca):{self.RESET}")
        if not fim_de_jogo:
            self.desenhar_cartas(self.motor.mao_dealer.cartas, ocultar_primeira=True)
            print(f"     Pontos: {self.BOLD}?{self.RESET}")
        else:
            self.desenhar_cartas(self.motor.mao_dealer.cartas, ocultar_primeira=False)
            cor_pts = self.VERMELHO if self.motor.mao_dealer.valor > 21 else self.VERDE
            print(f"     Pontos: {cor_pts}{self.motor.mao_dealer.valor}{self.RESET}")

        # Mão do Jogador
        print(f"\n  👤 {self.BOLD}VOCÊ (Jogador):{self.RESET}")
        self.desenhar_cartas(self.motor.jogador.mao.cartas)
        cor_pts_j = self.VERMELHO if self.motor.jogador.mao.valor > 21 else self.VERDE
        print(f"     Pontos: {cor_pts_j}{self.motor.jogador.mao.valor}{self.RESET}")
        print(f"\n{self.AMARELO}" + "-" * 65 + f"{self.RESET}")

    def iniciar_jogo(self) -> None:
        self.exibir_cabecalho()
        print(f"\n  Seu saldo: {self.VERDE}${self.motor.jogador.saldo}{self.RESET}")
        
        while True:
            try:
                msg = f"  {self.BOLD}Quanto deseja apostar? ${self.RESET}"
                aposta = int(input(msg).strip())
                if 0 < aposta <= self.motor.jogador.saldo:
                    break
                print(f"  {self.VERMELHO}❌ Saldo insuficiente ou valor inválido!{self.RESET}")
            except ValueError:
                print(f"  {self.VERMELHO}❌ Digite um número inteiro.{self.RESET}")

        self.motor.preparar_rodada(aposta)
        
        # Blackjack Natural
        res_bj = self.motor.verificar_blackjack_natural()
        if res_bj:
            self.mostrar_mesa(fim_de_jogo=True)
            self.exibir_banner_resultado("blackjack")
            self.digitar(f"  📢 {res_bj}", self.CIANO)
            time.sleep(3)
            return

        # Turno Jogador
        while True:
            self.mostrar_mesa(fim_de_jogo=False)
            
            if self.motor.jogador.mao.valor >= 21:
                time.sleep(1)
                break

            print(f"\n  {self.BOLD}AÇÕES:{self.RESET}  [1] Hit  [2] Stand", end="")
            if self.motor.jogador.saldo >= self.motor.jogador.aposta_atual:
                print("  [3] Double", end="")
            
            acao = input(f"\n  {self.BOLD}👉 Escolha:{self.RESET} ").strip()
            
            if acao == '1':
                self.motor.comprar_carta_jogador()
            elif acao == '2':
                break
            elif acao == '3' and self.motor.jogador.saldo >= self.motor.jogador.aposta_atual:
                self.motor.dobrar_aposta()
                break

        # Turno Dealer
        if self.motor.jogador.mao.valor <= 21:
            self.mostrar_mesa(fim_de_jogo=True)
            while self.motor.mao_dealer.valor < 17:
                self.digitar("  🤖 Dealer comprando...", self.AMARELO)
                time.sleep(1)
                self.motor.mao_dealer.adicionar_carta(self.motor.baralho.comprar_carta())
                self.mostrar_mesa(fim_de_jogo=True)

        # --- RESULTADO FINAL ---
        self.mostrar_mesa(fim_de_jogo=True)
        texto_resultado = self.motor.determinar_vencedor()

        # Lógica de seleção de banner aprimorada e precisa
        if "BLACKJACK" in texto_resultado:
            self.exibir_banner_resultado("blackjack")
        elif "Empate" in texto_resultado:
            self.exibir_banner_resultado("empate")
        elif "Você venceu" in texto_resultado or "O Dealer estourou" in texto_resultado:
            self.exibir_banner_resultado("vitoria")
        else:
            # Captura: "Você estourou", "A Banca venceu", ou qualquer derrota
            self.exibir_banner_resultado("derrota")

        self.digitar(f"  📢 {texto_resultado}", self.BOLD)
        input(f"\n  {self.AMARELO}Pressione ENTER para continuar...{self.RESET}")
