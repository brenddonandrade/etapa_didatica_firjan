from models.veiculo import Veiculo

class Caminhao(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, capacidade_carga: float):
        super().__init__(marca, modelo, ano)
        self.capacidade_carga = capacidade_carga

    # implementação do polimorfismo. Note que o retorno é diferente dos outros veículos filhos da classe veículo
    def abastecer(self, litros: float):
        if litros > 0:
            self.set_tanque(litros)
            return f"O caminhão {self._modelo} foi abastecido com {litros} litros de diesel de caminhão."
        return "Não foi possível abastecer devido a quantidade irregular de litros."
