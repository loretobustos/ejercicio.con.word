from empleado import Empleado
class Administrativo(Empleado):
    def __init__(self, bono, calcular_Sueldo, nombre, rut, sueldoBase):
        super().__init__(nombre, rut, sueldoBase)
        self.bono=bono
        self.calcular_Sueldo=calcular_Sueldo

    