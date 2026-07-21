# Código para explorar diferença dos paradigmas de Programação Estruturada e POO

# função simples que utiliza programação estruturada
def calcular_total_fatura(tipo_pagamento: str, valor_base: float, dias_atraso: int) -> float:
    if tipo_pagamento == "boleto":
        # Boletos têm taxa fixa de emissão e juros simples diários
        taxa_emissao = 2.50
        juros = (valor_base * 0.01) * dias_atraso if dias_atraso > 0 else 0
        return valor_base + taxa_emissao + juros

    elif tipo_pagamento == "cartao_credito":
        # Cartão cobra porcentagem da operadora e juros compostos
        taxa_operadora = valor_base * 0.03
        juros = valor_base * ((1.05) ** dias_atraso -
                              1) if dias_atraso > 0 else 0
        return valor_base + taxa_operadora + juros

    elif tipo_pagamento == "pix":
        # PIX dá desconto e não permite pagamento atrasado no nosso sistema
        if dias_atraso > 0:
            raise ValueError("PIX não aceita pagamento com atraso.")
        desconto = valor_base * 0.05
        return valor_base - desconto

    else:
        raise ValueError("Método de pagamento desconhecido")


# Paradigma de POO

# Implemetação da Classe
# classe mãe
class Pagamento:
    # inicializador (apenas configura o estado interno do objeto (atributos))
    def __init__(self, valor_base: float, dias_atraso: int = 0) -> None:
        self.valor_base = valor_base
        self.dias_atraso = dias_atraso

    # método
    def calcular_total(self):
        # Método que as classes filhas são obrigadas a implementar
        raise NotImplementedError(
            "As subclasses devem implementar este método")


# classe filho de Pagamento
class PagamentoBoleto(Pagamento):
    # implementação do código calcular_total que foi definido na classe mãe
    def calcular_total(self) -> float:
        taxa_emissao = 2.50
        juros = (self.valor_base * 0.01) * \
            self.dias_atraso if self.dias_atraso > 0 else 0
        return self.valor_base + taxa_emissao + juros


class PagamentoPix(Pagamento):
    # implementação do código calcular_total que foi definido na classe mãe
    # note que cada método de pagamento implementou uma forma desta função. Um exemplo do pilar de polimorfismo (múltiplas formas)
    def calcular_total(self):
        if self.dias_atraso > 0:
            raise ValueError("PIX não aceita pagamento com atraso.")
        return self.valor_base - (self.valor_base * 0.05)


# O sistema de faturamento real
faturas_do_mes = [
    PagamentoBoleto(15000.00, dias_atraso=5),
    PagamentoPix(5000.00, dias_atraso=0),
    PagamentoBoleto(8000.00, dias_atraso=0)
]

# Processamento da folha
faturamento_total = 0
for fatura in faturas_do_mes:
    # O loop não faz ideia de como a matemática funciona por baixo dos panos
    faturamento_total += fatura.calcular_total()

print(f"Total a receber: R$ {faturamento_total:.2f}")

if __name__ == 'main':
    pass
