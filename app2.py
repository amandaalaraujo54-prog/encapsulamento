class Carro:
    def __init__(self, modelo ,cor ,chassi):
        self.__modelo = modelo
        self.cor = cor
        self.__chassi = chassi
        self.km = 0

    def get_chassi(self):
        print(self.__chassi)

    def set_chassi(self, novo_chassi):
        self.__chassi = novo_chassi

    def get_modelo(self):
        print(self._modelo)

    def set_modelo(self, novo_modelo):
        self._modelo = novo_modelo

porsche = Carro("Turbo S", "Branco perola" , "9CA24P")

porsche.get_chassi()
print(porsche.cor)
print(porsche.km)
porsche.set_chassi("AU9438J")
porsche.get_chassi()




porsche.set_modelo("boxter")
porsche.get_modelo()
        