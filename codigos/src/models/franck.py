from abc import ABC, abstractmethod
class Veiculo(ABC):
    def __init__(self, marca: str, modelo: str, ano: int):

    def get_tanque(self):
        return self._tanque

    def set_tanque(self, litros: float):
        self._tanque += litros

    # método abstrato 
    @abstractmethod
    def abastecer(self, litros: float):
        pass


class Aviao(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, empuxo: int):
    
    # implementação do polimorfismo. Note que o retorno é diferente dos outros veículos filhos da classe veículo
    def abastecer(self, litros: float):
        if litros > 0:
            self.set_tanque(litros)
            return f"O avião {self._modelo} foi abastecido com {litros} de diesel de avião."
        return "Não foi possível abastecer devido a quantidade irregular de litros."


class Carro(Veiculo):
    def __init__(self, marca:str, modelo: str, ano: int, portas: int):
        super().__init__(marca, modelo, ano)
        self.portas = portas


    # implementação do polimorfismo. Note que o retorno é diferente dos outros veículos filhos da classe veículo
    def abastecer(self, litros: float):
        if litros > 0:
            self.set_tanque(litros)
            return f"O carro {self._modelo} foi abastecido com {litros} de etanol."
        return "Não foi possível abastecer devido a quantidade irregular de litros."
