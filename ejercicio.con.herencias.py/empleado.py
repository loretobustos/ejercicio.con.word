class Empleado():
    def __init__(self, nombre, rut, sueldoBase):
        self.nombre=nombre
        self.rut=rut
        self.sueldoBase=sueldoBase

    def mostrarEmpleado(self):
        print("Empleado")
        print("Nombre:     ",self.nombre)
        print("RUT:        ",self.rut)
        print("Sueldo Base:",self.sueldoBase)

    def calcularSueldo(self):
        self.sueldoBase=input("Ingrese el sueldo: ")
        print("El sueldo base es de $: ")