from models.veiculo import Veiculo

class Moto(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, cilindradas: int):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas


    # implementação do polimorfismo. Note que o retorno é diferente dos outros veículos filhos da classe veículo
    def abastecer(self, litros: float):
        if litros > 0:
            self.set_tanque(litros)
            return f"A moto {self._modelo} foi abastecida com {litros} litros de gasolina."
        return "Não foi possível abastecer devido a quantidade irregular de litros."
    

