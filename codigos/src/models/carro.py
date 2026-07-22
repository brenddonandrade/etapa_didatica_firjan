from models.veiculo import Veiculo

class Carro(Veiculo):
    def __init__(self, marca:str, modelo: str, ano: int, portas: int):
        super().__init__(marca, modelo, ano)
        self.portas = portas


    # implementação do polimorfismo. Note que o retorno é diferente dos outros veículos filhos da classe veículo
    def abastecer(self, litros: float):
        if litros > 0:
            self.set_tanque(litros)
            return f"O carro {self._modelo} foi abastecido com {litros} litros de etanol."
        return "Não foi possível abastecer devido a quantidade irregular de litros."


    def abrir_porta(self, numero_porta: int):
        if 1 <= numero_porta <= self.portas:
            return f"A porta {numero_porta} foi aberta."
        return "Número de porta inválido"
