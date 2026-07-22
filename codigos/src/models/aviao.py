from models.veiculo import Veiculo

class Aviao(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, empuxo: int):
        super().__init__(marca, modelo, ano)
        self.libras_de_empuxo = empuxo
    
    # implementação do polimorfismo. Note que o retorno é diferente dos outros veículos filhos da classe veículo
    def abastecer(self, litros: float):
        if litros > 0:
            self.set_tanque(litros)
            return f"O avião {self._modelo} foi abastecido com {litros} litros de diesel de avião."
        return "Não foi possível abastecer devido a quantidade irregular de litros."

