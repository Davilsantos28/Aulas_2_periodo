class Animal:
    def __init__(self, especie, grupo, peso, altura):
        self.especie = especie
        self.grupo = grupo
        self.peso = peso
        self.altura = altura

    def exibir_mensagem(self):
        print(f'Esse animal e um {self.especie}, do grupo dos {self.grupo}, ele tem um peso de {self.peso} e uma altura de {self.peso}.')


gato = Animal('SRD', 'mamifero', '3,0', '1,2')
gato.exibir_mensagem()
