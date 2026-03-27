# 🎰 Grand Cassino IgorDev - Blackjack 21 (Terminal)

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)
![Architecture](https://img.shields.io/badge/Architecture-Clean_Code-success)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

Um jogo de Blackjack (21) completo e interativo desenvolvido inteiramente em Python para o terminal. Este projeto foi criado para demonstrar habilidades sólidas em **Programação Orientada a Objetos (POO)**, **Arquitetura de Software**, **Regras de Negócio Complexas** e **Experiência do Usuário (UX/UI)** em interfaces de texto.

## ✨ Destaques do Projeto

*   **Arquitetura Modular:** Separação clara entre Dados (`models`), Lógica (`logic`) e Interface (`view`), seguindo princípios do padrão MVC (Model-View-Controller).
*   **Regras de Negócio Reais:**
    *   **Lógica Dinâmica do Ás:** O valor do Ás alterna entre 1 ou 11 automaticamente para evitar que o jogador estoure.
    *   **IA do Dealer:** O dealer segue a regra profissional de "parar no 17" (*Soft 17*).
    *   **Double Down:** Opção estratégica de dobrar a aposta comprando apenas mais uma carta.
    *   **Sapato de Cassino (Shoe):** Utiliza **6 baralhos misturados** simultaneamente (312 cartas) para simular um ambiente real de cassino.
*   **Sistema de Economia:** Gerenciamento persistente de saldo e apostas com validação rigorosa de entradas.
*   **UX/UI no Terminal:**
    *   Renderização de cartas em **ASCII Art** com detecção automática de cores para os naipes.
    *   Efeito de animação de "máquina de escrever" para maior imersão.
    *   Interface limpa com atualização dinâmica da mesa.

## 📁 Estrutura do Projeto

O código está organizado em pacotes lógicos para facilitar a manutenção:

```text
blackjack_terminal/
├── src/
│   ├── models/           # Entidades do Domínio
│   │   ├── baralho.py    # Lógica de criação e gestão do "Shoe"
│   │   ├── carta.py      # Representação e visual das cartas
│   │   └── mao.py        # Cálculo de pontos e inteligência do Ás
│   ├── logic/            # Casos de Uso / Motor do Jogo
│   │   └── motor_jogo.py # Controle de turnos, vitórias e apostas
│   └── view/             # Interface do Usuário
│       └── interface.py  # Renderização ASCII, menus e interação
├── main.py               # Ponto de entrada do aplicativo
├── requirements.txt      # (Vazio) - Dependências zero
└── README.md             # Documentação do projeto
```

## 🚀 Como Jogar

### Pré-requisitos
*   Python 3.8 ou superior instalado.

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Igorls34/blackjack-terminal.git
   ```

2. **Acesse a pasta:**
   ```bash
   cd blackjack-terminal
   ```

3. **Inicie o jogo:**
   ```bash
   python main.py
   ```

## 🧠 Conceitos Técnicos Aplicados

*   **Encapsulamento:** As regras de negócio estão blindadas no motor do jogo; a interface apenas consome métodos públicos.
*   **Type Hinting:** Código fortemente tipado para garantir robustez e facilitar a manutenção futura.
*   **Clean Code:** Métodos pequenos, nomes descritivos e responsabilidades bem definidas.
*   **Tratamento de Exceções:** Proteção contra entradas inválidas do usuário e encerramento gracioso via `CTRL+C`.
*   **Compatibilidade:** Força o encoding UTF-8 para garantir que os símbolos dos naipes (♠ ♥ ♦ ♣) funcionem em qualquer sistema operacional.

---
Desenvolvido com ❤️ por **Igor** - Desenvolvedor Full-stack.
