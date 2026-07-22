# Etapa Firjan 

Este documento foi desenhado com foco no ensino e na avaliação, explicando detalhadamente os conceitos e guiando o avaliador na execução através de um ambiente moderno e eficiente com o gerenciador de pacotes `uv`.

```markdown
# Sistema de Veículos - Fundamentos da POO com Python

Este projeto foi desenvolvido como demonstração técnica para processos seletivos. O objetivo é apresentar de forma didática os quatro pilares da Programação Orientada a Objetos (POO) utilizando a linguagem Python, através da modelagem de um sistema de veículos.

## 📚 Conceitos Abordados

O código foi estruturado para demonstrar na prática os seguintes fundamentos:

*   **Abstração:** Implementada através da classe `Veiculo` no arquivo `veiculo.py`. Ela utiliza o módulo `abc` para definir uma classe que não pode ser instanciada diretamente, servindo apenas como um molde (contrato) para outros veículos. O método `abastecer` é um `@abstractmethod`, forçando as classes filhas a implementarem essa funcionalidade.
*   **Encapsulamento:** Os atributos da classe `Veiculo` são protegidos usando um sublinhado (ex: `_marca`, `_tanque`), indicando que não devem ser acessados diretamente de fora da classe. Para manipular esses dados de forma segura, foram criados métodos acessadores (getters) e modificadores (setters), como `get_velocidade()` e `set_tanque()`.
*   **Herança:** As classes `Carro`, `Moto`, `Caminhao` e `Aviao` herdam as características (atributos e métodos) da classe pai `Veiculo` utilizando `super().__init__()`. Por exemplo, a classe `Carro` reaproveita a estrutura básica e adiciona atributos específicos, como `portas`.
*   **Polimorfismo:** O método `abastecer(litros)` é implementado de maneira distinta em cada classe filha. Enquanto um `Carro` é abastecido com etanol, uma `Moto` é abastecida com gasolina, e um `Aviao` recebe diesel de aviação. Uma mesma chamada de método produz resultados diferentes dependendo do objeto que a invoca.

## 🗂️ Estrutura do Projeto

```text
.
├── codigos
│   └── src
│       ├── main.py             # Script principal de demonstração
│       └── models
│           ├── veiculo.py      # Classe Abstrata (Mãe)
│           ├── carro.py        # Classe Filha
│           ├── moto.py         # Classe Filha
│           ├── caminhao.py     # Classe Filha
│           └── aviao.py        # Classe Filha
├── pyproject.toml
├── README.md
└── uv.lock

```

## 🚀 Como testar e executar o projeto

Para garantir a melhor performance e isolamento de dependências, este projeto utiliza o gerenciador de pacotes e ambientes virtuais **uv**.

### Pré-requisitos

Certifique-se de ter o `uv` instalado no seu sistema, o que traz bastante agilidade e otimização para gerenciar o ambiente Python. Caso não tenha, instale via shell:

```bash
curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh

```

*(Para Windows, utilize: `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`)*

### Passo 1: Preparando o ambiente

Navegue até a raiz do projeto e sincronize o ambiente virtual. O `uv` criará automaticamente o ambiente (`.venv`) e fará a leitura do arquivo `pyproject.toml` e `uv.lock`.

```bash
uv sync

```

### Passo 2: Executando o código

Com o ambiente configurado, basta rodar o arquivo principal para ver a POO em funcionamento no terminal:

```bash
uv run python codigos/src/main.py

```

### O que você verá no terminal:

Ao rodar o script, o sistema irá instanciar diferentes veículos, agrupá-los e simular o abastecimento, provando o funcionamento do polimorfismo e dos métodos herdados e específicos.
