from dadosbanco import DadosBanco
from dadospessoa import DadosPessoa



davil = DadosBanco( '0050', 'corrente', '099003', '0704')
davi = DadosPessoa( 'Davi Leite', '090.022.524-04', 'davidol@gmail.com', '99999999')

davil.dadosconta()
davi.dadospessoa()
davil.monstrasaldo()