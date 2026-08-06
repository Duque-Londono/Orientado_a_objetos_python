class CuentaBancaria:
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        self._titular = titular
        self._saldo = 0.0 
        self.saldo = saldo_inicial
    
    @property
    def titular(self) -> str:
        return self._titular
    
    @property
    def saldo(self):
        return self._saldo
    
    @saldo.setter
    def saldo(self, nuevo_saldo):
        if nuevo_saldo < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = nuevo_saldo

    def depositar(self, cantidad: float) -> bool:
        if cantidad > 0:
            self._saldo = self._saldo + cantidad
            return True
        else:
            return False
    
    def retirar(self, cantidad: float) -> bool:
        if cantidad > 0 and cantidad <= self._saldo:
            self._saldo = self._saldo - cantidad
            return True
        else:
            return False

def main():
    print("Creacion de la cuenta bancaria")
    cuenta = CuentaBancaria("Juan Pérez", 100.0)
    print("Titular:", cuenta.titular)
    print("Saldo inicial:", cuenta.saldo)
    print()

    print("Deposito de dinero")
    exito_deposito = cuenta.depositar(50.0)
    print("¿Depósito exitoso?:", exito_deposito)
    print("Nuevo saldo:", cuenta.saldo)
    print()

    print("Intentando depositar una cantidad negativa")
    exito_deposito_malo = cuenta.depositar(-20.0)
    print("¿Depósito exitoso?:", exito_deposito_malo)
    print("Saldo actual:", cuenta.saldo)
    print()

    print("Retirando dinero")
    exito_retiro = cuenta.retirar(30.0)
    print("¿Retiro exitoso?:", exito_retiro)
    print("Nuevo saldo:", cuenta.saldo)
    print()

    print("Intentando retirar más de lo disponible")
    exito_retiro_malo = cuenta.retirar(500.0)
    print("¿Retiro exitoso?:", exito_retiro_malo)
    print("Saldo actual:", cuenta.saldo)
    print()

    print("Intentando asignar saldo negativo directamente")
    try:
        cuenta.saldo = -100.0
    except ValueError as e:
        print("Error capturado correctamente:", e)

if __name__ == "__main__":
    main()