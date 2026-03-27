import os
import time
import sys
from src.logic.motor_jogo import MotorJogo

class InterfaceTerminal:
    """Gerencia a exibição visual do jogo no terminal e a interação com o usuário."""

    def __init__(self):
        self.motor = MotorJogo()

    def digitar(self, texto: str, velocidade: float = 0.015) -> None:
        """Cria o efeito visual de digitação letra por letra."""
        for char in texto:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(velocidade)
        print()
    
    def desenhar_cartas(self, cartas: list, ocultar_primeira: bool = False) -> None:
        """Desenha as cartas lado a lado usando ASCII Art e cores."""
        linhas = ["", "", "", "", ""]
        
        for i, carta in enumerate(cartas):
            if ocultar_primeira and i == 0:
                linhas[0] += "┌─────────┐  "
                linhas[1] += "│ ░░░░░░░ │  "
                linhas[2] += "│ ░ CAS ░ │  "
                linhas[3] += "│ ░░░░░░░ │  "
                linhas[4] += "└─────────┘  "
            else:
                n = carta.obter_nome_curto().ljust(2)
                s = carta.obter_simbolo()
                n_inv = carta.obter_nome_curto().rjust(2)
                
                # \033[91m é o código ANSI para vermelho. \033[0m reseta a cor.
                cor = '\033[91m' if carta.naipe in ['Copas', 'Ouros'] else '\033[0m'
                reset = '\033[0m'

                linhas[0] += "┌─────────┐  "
                linhas[1] += f"│ {cor}{n}{reset}      │  "
                linhas[2] += f"│    {cor}{s}{reset}    │  "
                linhas[3] += f"│      {cor}{n_inv}{reset} │  "
                linhas[4] += "└─────────┘  "

        # Imprime as cartas construídas linha por linha
        for linha in linhas:
            print(linha)

    def limpar_tela(self) -> None:
        os.system('cls' if os.name == 'nt' else 'clear')

    def exibir_cabecalho(self) -> None:
        self.limpar_tela()
        print("=" * 55)
        print(" ♠ ♥ ♦ ♣   GRAND CASSINO IGORDEV - 21   ♣ ♦ ♥ ♠")
        print("=" * 55)

    def menu_principal(self) -> None:
        while True:
            self.exibir_cabecalho()
            print(f"\n💰 SALDO ATUAL: ${self.motor.saldo}")
            print("\n[ 1 ] Jogar Nova Partida")
            print("[ 2 ] Ler as Regras")
            print("[ 3 ] Sair do Jogo")
            
            opcao = input("\nEscolha uma opção: ").strip()
            
            if opcao == '1':
                if self.motor.saldo <= 0:
                    self.digitar("\n❌ Você faliu! O Cassino te expulsou. Reinicie o jogo.", 0.03)
                    break
                self.iniciar_jogo()
            elif opcao == '2':
                self.mostrar_regras()
            elif opcao == '3':
                self.digitar("\nEncerrando o sistema... Até a próxima, Igor! 👋\n", 0.03)
                break
            else:
                self.digitar("\n❌ Opção inválida!", 0.02)
                time.sleep(1)

    def mostrar_regras(self) -> None:
        self.exibir_cabecalho()
        print("\n--- REGRAS DO 21 ---\n")
        regras = [
            "1. Tente somar mais pontos que o Dealer sem passar de 21.",
            "2. Valete (J), Dama (Q) e Rei (K) valem 10 pontos.",
            "3. O Ás (A) vale 1 ou 11 pontos automaticamente.",
            "4. O Dealer DEVE pedir cartas até ter pelo menos 17.",
            "5. DOBRAR: Você dobra a aposta, compra SÓ MAIS UMA carta e encerra o turno."
        ]
        for regra in regras:
            self.digitar(regra, 0.01)
        input("\nPressione ENTER para voltar ao menu...")

    def mostrar_mesa(self, fim_de_jogo: bool = False) -> None:
        """Imprime a mesa com as cartas gigantes."""
        self.exibir_cabecalho()
        
        print(f"💰 Saldo: ${self.motor.saldo}  |  💵 Aposta na Mesa: ${self.motor.aposta_atual}")
        print("-" * 55)
        
        print("\n🤖 DEALER (Banca):")
        if not fim_de_jogo:
            self.desenhar_cartas(self.motor.mao_dealer.cartas, ocultar_primeira=True)
            print("  Total:  ?")
        else:
            self.desenhar_cartas(self.motor.mao_dealer.cartas, ocultar_primeira=False)
            print(f"  Total:  {self.motor.mao_dealer.valor}")

        print("\n👤 VOCÊ (Jogador):")
        self.desenhar_cartas(self.motor.mao_jogador.cartas)
        print(f"  Total:  {self.motor.mao_jogador.valor}\n")
        print("-" * 55)

    def iniciar_jogo(self) -> None:
        self.exibir_cabecalho()
        print(f"\nSeu saldo atual é de ${self.motor.saldo}")
        
        # Sistema de input de aposta seguro
        while True:
            try:
                aposta = int(input("Quanto deseja apostar nesta rodada? $").strip())
                if 0 < aposta <= self.motor.saldo:
                    break
                else:
                    print("❌ Valor inválido! Você não tem esse saldo ou digitou 0.")
            except ValueError:
                print("❌ Por favor, digite um número inteiro.")

        self.motor.preparar_rodada(aposta)
        
        # --- TURNO DO JOGADOR ---
        while True:
            self.mostrar_mesa(fim_de_jogo=False)
            
            if self.motor.mao_jogador.valor == 21:
                self.digitar("\n🌟 Você atingiu 21 pontos! Turno encerrado automaticamente.", 0.03)
                time.sleep(2)
                break
            
            if self.motor.jogador_estourou():
                self.digitar("\n💥 ESTOUROU! Você passou de 21.", 0.03)
                time.sleep(1.5)
                break

            print("\nSUAS AÇÕES:")
            print("[ 1 ] 🃏 Pedir Carta (Hit)")
            print("[ 2 ] 🛑 Manter (Stand)")
            
            # Só mostra a opção de dobrar se tiver saldo suficiente
            pode_dobrar = self.motor.saldo >= self.motor.aposta_atual
            if pode_dobrar:
                print("[ 3 ] ⏫ Dobrar (Double Down)")
            
            acao = input("\n👉 Escolha sua jogada: ").strip()
            
            if acao == '1':
                self.digitar("\nDistribuindo carta...", 0.02)
                self.motor.comprar_carta_jogador()
                self.mostrar_mesa(fim_de_jogo=False) # Atualiza a mesa instantaneamente
                time.sleep(0.8) # Pausa dramática para ver a nova carta chegando
            elif acao == '2':
                self.digitar("\nVocê manteve sua mão. Vez do Dealer...", 0.02)
                time.sleep(1)
                break
            elif acao == '3' and pode_dobrar:
                self.digitar("\nDobrando a aposta! Você receberá apenas mais UMA carta...", 0.03)
                time.sleep(1)
                self.motor.dobrar_aposta()
                self.mostrar_mesa(fim_de_jogo=False)
                time.sleep(1.5)
                
                # ADICIONE ESTAS LINHAS: Verifica se a carta extra causou estouro
                if self.motor.jogador_estourou():
                    self.digitar("\n💥 Que azar! A carta extra fez você estourar.", 0.03)
                    time.sleep(2)
                    
                break
            else:
                self.digitar("\n❌ Comando inválido!", 0.02)
                time.sleep(1)

        # --- TURNO DO DEALER ---
        if not self.motor.jogador_estourou():
            self.digitar("\nO Dealer está revelando a carta oculta...", 0.03)
            # Mostra a mesa com a carta do dealer revelada antes dele começar a comprar
            self.mostrar_mesa(fim_de_jogo=True)
            time.sleep(1.5)
            
            # Animação manual das cartas do Dealer
            while self.motor.mao_dealer.valor < 17:
                self.digitar("O Dealer compra uma carta...", 0.02)
                time.sleep(0.5)
                
                # Compra a carta e adiciona à mão
                self.motor.comprar_carta_dealer()
                
                # Mostra a mesa atualizada
                self.mostrar_mesa(fim_de_jogo=True)
                time.sleep(1.5) # Pausa dramática para cada carta comprada

        # --- RESULTADO FINAL ---
        self.mostrar_mesa(fim_de_jogo=True)
        resultado = self.motor.determinar_vencedor()
        
        self.digitar(f"\n📢 RESULTADO: {resultado}", 0.04)
        input("\nPressione ENTER para voltar ao menu...")