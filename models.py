from dataclasses import dataclass
from typing import List

@dataclass
class Empleado:
    cedula: str
    nombre: str
    sueldo: float
    departamento: str
    cargo: str

    def getJson(self) -> dict:
        return self.__dict__

@dataclass
class DetalleNomina:
    id: int
    empleado: Empleado
    sueldo: float
    bono: float
    prestamo: float
    tot_ing: float
    iess: float
    tot_des: float
    neto: float

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "empleado": self.empleado.nombre,
            "cedula": self.empleado.cedula,
            "sueldo": self.sueldo,
            "bono": self.bono,
            "tot_ing": self.tot_ing,
            "iess": self.iess,
            "prestamo": self.prestamo,
            "tot_des": self.tot_des,
            "neto": self.neto
        }

class Nomina:
    BONO = 50.0
    PRESTAMO = 20.0

    def __init__(self, id_: int, aniomes: str):
        self.id = id_
        self.aniomes = aniomes
        self.tot_ing = 0.0
        self.tot_des = 0.0
        self.neto = 0.0
        self.detalles: List[DetalleNomina] = []

    class Resumen:
        def __init__(self, tot_ing, tot_des, neto, cantidad):
            self.tot_ing = tot_ing
            self.tot_des = tot_des
            self.neto = neto
            self.cantidad = cantidad

        def to_dict(self):
            return self.__dict__

    def add_detalle(self, detalle: DetalleNomina):
        self.detalles.append(detalle)
        self.tot_ing += detalle.tot_ing
        self.tot_des += detalle.tot_des
        self.neto += detalle.neto

    def generar_resumen(self):
        return Nomina.Resumen(self.tot_ing, self.tot_des, self.neto, len(self.detalles))

    def to_dict(self):
        return {
            "id": self.id,
            "aniomes": self.aniomes,
            "tot_ing": self.tot_ing,
            "tot_des": self.tot_des,
            "neto": self.neto,
            "detalles": [d.to_dict() for d in self.detalles]
        }
