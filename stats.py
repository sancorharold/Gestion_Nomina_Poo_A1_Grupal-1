from functools import reduce
from .models import Nomina

class EstadisticasNomina:
    @staticmethod
    def total_empleados(nomina: Nomina):
        return len(nomina.detalles)

    @staticmethod
    def total_neto(nomina: Nomina):
        return reduce(lambda a,b: a+b, [d.neto for d in nomina.detalles], 0)

    @staticmethod
    def promedio_sueldos(nomina: Nomina):
        sueldos = [d.sueldo for d in nomina.detalles]
        return sum(sueldos)/len(sueldos) if sueldos else 0

    @staticmethod
    def empleado_mayor_neto(nomina: Nomina):
        return max(nomina.detalles, key=lambda d: d.neto, default=None)

    @staticmethod
    def empleado_menor_neto(nomina: Nomina):
        return min(nomina.detalles, key=lambda d: d.neto, default=None)
