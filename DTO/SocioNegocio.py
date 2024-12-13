class SocioNegocio:
    def __init__(self, run, nom, ape, direc, fono, correo):
        # Asignación de los valores de los parámetros a los atributos del objeto
        self.run = run
        self.nombre = nom
        self.apellido = ape
        self.direccion = direc
        self.fono = fono
        self.correo = correo

    def __str__(self):
        # Método para representar el objeto como una cadena de texto
        return f"{self.nombre} {self.apellido} - {self.run}"
