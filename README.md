# Sistema de Faturamento - Demonstração POO e Testes Unitários

Este repositório demonstra a aplicação de **Programação Orientada a Objetos (POO)** para resolver problemas de regras de negócio variáveis (diferentes métodos de pagamento) e como esse paradigma facilita a criação de testes unitários isolados e confiáveis.

## 🚀 Como executar os testes

1. Clone o repositório.
2. Instale o Pytest (preferencialmente em um ambiente virtual, considerando o uv como gerenciador):
   `uv init & uv sync`
3. Na raiz do projeto, rode os testes com detalhamento:
   `python ./src/main.py`

## 🧠 Por que POO facilita os testes neste cenário?

Se usássemos uma abordagem procedural (uma única função com vários `if/elif` para validar o método de pagamento), nossos testes seriam frágeis. Uma alteração na regra do PIX poderia acidentalmente quebrar a lógica do Boleto se a indentação ou a ordem das condições fosse alterada. 

Ao aplicar POO:
- **Isolamento Total:** A classe `PagamentoPix` não sabe que a classe `PagamentoBoleto` existe. Os testes de uma não interferem na outra.
- **Cobertura Clara:** É muito mais fácil garantir que cobrimos 100% do código. Testamos o objeto em seus estados válidos (sem atraso) e inválidos (com atraso).
- **Escalabilidade Segura:** Se a empresa solicitar a adição de pagamentos por `CartaoDeCredito` amanhã, criaremos uma nova classe e um novo bloco de testes. Nenhum teste existente do Pix ou do Boleto precisará ser modificado, respeitando o princípio *Open/Closed* do SOLID.