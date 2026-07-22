from abc import ABC, abstractmethod

# implementação da classe veículo
class Veiculo(ABC):
    # função que instância a classe
    def __init__(self, marca: str, modelo: str, ano: int):
        # definindo os atributos do objeto 
        # Encapsulamento (atributo protegido "_atributo")
        self._marca = marca
        self._modelo = modelo
        self._ano = ano
        self._velocidade = 0
        self._tanque = 0
    
    # getter (acessador) e setter (modificador) para encapsulamento
    def get_velocidade(self):
        return self._velocidade

    def get_tanque(self):
        return self._tanque

    def set_velocidade(self, velocidade: int):
        if velocidade >=0:
            self._velocidade = velocidade

    def set_tanque(self, litros: float):
        self._tanque += litros

    # método abstrato 
    @abstractmethod
    def abastecer(self, litros: float):
        pass

    def __str__(self):
        return f'{self._marca} {self._modelo} {self._ano}'
