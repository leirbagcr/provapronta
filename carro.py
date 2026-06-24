class Carro:
    def __init__(self,marca,modelo,placa,valor_diaria,):
        self.marca = marca
        self.modelo = modelo
        self.placa = placa
        self.valor_diaria = valor_diaria
        self.quilometragem = 0
        self.disponivel = True

    def exibir(self):
        print(f"Carro {self.marca}-{self.modelo}-{self.placa}-{self.valor_diaria}")
    
    def alugar(self):
        if(self.disponivel == True):
            self.disponivel = False
            print("carro reservado com sucesso!")
        else:
            print("O carro já foi reservado!")
        
    def devolver(self, nova_quilometragem):
        if(self.disponivel == False):
            if(nova_quilometragem >= self.quilometragem):
                self.disponivel = True
                print("carro devolvido com sucesso!")
            else:
                print("a quilometragem do carro deve estar maior que a inicial!")
        else:
            print("O carro ja foi devolvido")
        