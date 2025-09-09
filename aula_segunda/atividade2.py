class veiculo:
    def __init__(self, marca, cor, tipo, modelo, qrodas, capacidade):
        self.marca = marca
        self.cor = cor
        self.tipo = tipo
        self.modelo = modelo
        self.qrodas = qrodas
        self.capacidade = capacidade

    def exibir_mensagem(self):
        print(f'Esse veiculo e um {self.tipo}, da marca {self.marca}, ele e do modelo {self.modelo}, ele e da cor {self.cor} tem {self.qrodas} rodas e tem uma capacidade de {self.capacidade} pessoas.')


carro = veiculo('Toyota','Azul','carro','Yaris', 4,5)
moto = veiculo('Honda','Verde','moto','XRE', 2, 2)

carro.exibir_mensagem()
moto.exibir_mensagem()