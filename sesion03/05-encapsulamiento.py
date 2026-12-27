
class Cliente:
    def __init__(self, nombre: str, saldo: int):
        self.nombre = nombre
        self._saldo = saldo

    # GETTERS
    @property
    def saldo(self):
        return self._saldo

    @property
    def display_saldo(self):
        return f"S/ {self.saldo}"

    # SETTERS
    @saldo.setter
    def saldo(self, saldo_nuevo):
        if saldo_nuevo > self._saldo or saldo_nuevo < 0:
            return None

        self._saldo = saldo_nuevo



c1 = Cliente("Erick", 5_000)

def pagar(cliente: Cliente, monto: int):
    cliente.saldo -= monto

pagar(c1, 1_000)

print(c1.saldo, c1.display_saldo)