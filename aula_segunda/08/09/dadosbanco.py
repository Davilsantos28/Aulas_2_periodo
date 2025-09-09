class DadosBanco:
    def __init__(self, agencia, tipo_de_conta, numero_conta, saldo):
        self.agencia = agencia
        self.tipo_de_conta = tipo_de_conta
        self.numero_conta = numero_conta
        self.saldo = saldo


    def dadosconta(self):
        print(f'Conta: A sua agencia e {self.agencia}, seu numero de conta e {self.numero_conta}, o tipo dela  {self.tipo_de_conta}')

    def  monstrasaldo(self):
        print(f'Esse e seu Saldo: {self.saldo}')    
 

