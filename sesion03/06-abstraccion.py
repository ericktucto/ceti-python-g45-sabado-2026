from abc import ABC, abstractmethod

class MetodoPago(ABC):
    @abstractmethod
    def pagar(self):
        pass

class PagoYape(MetodoPago):
    def pagar(self):
        print("Pagando con yape")

class PagoTarjetaCredito(MetodoPago):
    def pagar(self):
        print("Pagando con tarjeta credito")

class PagoEfectivo(MetodoPago):
    def pagar(self):
        print("Pagando con efectivo")



py = PagoYape()

py.pagar()

def checkout(mp: MetodoPago):
    mp.pagar()


checkout(PagoEfectivo())
