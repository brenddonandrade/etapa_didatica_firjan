from abc import ABC, abstractmethod

# implementação da classe veículo
class Veiculo:
    # função que instância a classe
    def __init__(self, marca: str, modelo: str, ano: int):
        # definindo os atributos do objeto 
        self._marca = marca
        self._modelo = modelo
        self._ano = ano
        self._velocidade = 0

    # definindo um método (ação)
    def estado_veiculo(self, estado: bool):
        self.veiculo_ligado = estado # True or False

# criando dois objetos 
veiculo1 = Veiculo('Toyota', 'Corolla', 2025)
veiculo2 = Veiculo('Yamaha', 'Lander', 2025)

# ligando veiculo1
veiculo1.estado_veiculo(True)

if __name__=='__main__': 
    # criando objetos a partir da classe Veiculo
    veiculo1 = Veiculo('Toytoa', 'Corolla', 2025)
