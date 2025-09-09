class DadosPessoa:
    def __init__(self, nome_completo, cpf, email, telefone):
        self.nome_completo = nome_completo
        self.cpf = cpf
        self.email = email
        self.telefone = telefone 


    def dadospessoa(self):
        print(f'Seja bem-vindo Sr.{self.nome_completo} do cpf: {self.cpf} do email: {self.email} e do telefone: {self.telefone}')   