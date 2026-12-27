class Usuario:
    def __init__(self, nombre: str, email: str):
        self.nombre = nombre
        self.email = email

    def presentarse(self) -> str:
        return f"Hola, soy {self.nombre}"

class Cliente(Usuario):
    def presentarse(self):
        return f"Hola, soy cliente y quiero comprar"

class Vendedor(Usuario):
    def presentarse(self):
        return f"Hola, soy vendedor y quiero vender"

lista = [Usuario("Ana", "ana@mail.com"), Cliente("Pedro", "pedro@mail.com"), Vendedor("Juan", "juan@mail.com")]

for elemento in lista:
    print(elemento.presentarse())