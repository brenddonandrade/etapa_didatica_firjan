from models.carro import Carro
from models.moto import Moto
from models.aviao import Aviao
from models.caminhao import Caminhao

def demonstrar_poo():
    # 1. Instanciando objetos a partir das classes derivadas
    carro_passeio = Carro(marca="Fiat", modelo="Mobi", ano=2025, portas=4)
    scooter = Moto(marca="Honda", modelo="Lead 110", ano=2015, cilindradas=110)
    jato = Aviao(marca="Boeing", modelo="737", ano=2010, empuxo=20000)
    caminhao_carga = Caminhao(marca="Volvo", modelo="FH16", ano=2024, capacidade_carga=250)

    # Agrupando os veículos (todos são filhos da classe abstrata Veiculo)
    frota = [carro_passeio, scooter, jato, caminhao_carga]

    print("--- Demonstrando Polimorfismo ---")
    for veiculo in frota:
        # O mesmo método 'abastecer' responde de forma diferente para cada objeto
        print(veiculo.abastecer(20))
        
    print("\n--- Demonstrando Encapsulamento e Métodos Específicos ---")
    # Utilizando getters da classe pai
    print(f"Tanque do {carro_passeio._modelo}: {carro_passeio.get_tanque()} litros")
    
    # Utilizando método específico da classe filha
    print(carro_passeio.abrir_porta(2))

if __name__ == "__main__":
    demonstrar_poo()
