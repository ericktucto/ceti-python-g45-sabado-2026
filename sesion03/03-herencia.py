class Usuario:
    def __init__(self, nombre: str, email: str):
        self.nombre = nombre
        self.email = email

    def presentarse(self) -> str:
        return f"Hola, soy {self.nombre}"

u1 = Usuario("Ana", "ana@mail.com")
print(u1, u1.nombre, u1.email, u1.presentarse())

class Notificable:
    def notificar(self):
        return "Notificando..."


class Cliente(Usuario, Notificable):
    def __init__(self, nombre: str, email: str, saldo: int):
        super().__init__(nombre, email)
        self.saldo = saldo

    def comprar(self):
        return f"{self.nombre} compra"


c1 = Cliente("erick", "erick@ericktucto.com", 5000)
print(c1, c1.email, c1.saldo)
print(c1.comprar())
print(Cliente.__mro__)