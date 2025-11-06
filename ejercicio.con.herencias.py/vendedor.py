from empleado import Empleado
class Vendedor():
    def __init__(self, comision, calcularSueldo, nombre, rut, sueldoBase):
        super().__init__(nombre, rut, sueldoBase)
        