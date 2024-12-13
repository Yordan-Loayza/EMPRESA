from DTO.SocioNegocio import SocioNegocio
from DTO.Tipo import Tipo_Usuario
from UTILS.errorhandler import ErrorHandler



class Cliente(SocioNegocio):
    def __init__(self, run, nom, ape, direc, fono, correo, tipo, montoCredito=500, deuda=0):
        super().__init__(run, nom, ape, direc, fono, correo)
        self.tipo = tipo
        self.montoCredito = montoCredito
        self.deuda = deuda

    def __str__(self):
        return f"{super().nombre} {super().apellido} - {self.nombre}"

    def pagar(self, monto):
        try:
            # Verificamos que el monto sea un número positivo
            if monto > 0:
                self.deuda -= monto
                print(f'Se pagaron {monto} pesos.\nDeuda actual: {self.deuda} pesos')
            else:
                raise ValueError("El monto a pagar debe ser mayor a cero")
        except ValueError as ve:
            print(f"Error de valor: {ve}")
        except Exception as e:
            ErrorHandler.manejar_error(e)