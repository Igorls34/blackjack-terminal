from src.view.interface import InterfaceTerminal
import sys

def main() -> None:
    sys.stdout.reconfigure(encoding='utf-8')
    jogo = InterfaceTerminal()
    try:
        # Agora o jogo inicia pelo Menu Principal
        jogo.menu_principal() 
    except KeyboardInterrupt:
        print("\n\nJogo interrompido pelo usuário. Obrigado por jogar e até logo! 👋")

if __name__ == "__main__":
    main()