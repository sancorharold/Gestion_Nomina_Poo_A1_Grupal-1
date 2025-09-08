from datetime import datetime
from .models import Nomina, DetalleNomina
from .utils import JsonFile
from .repository import RepositorioEmpleados

class GeneradorNomina:
    def __init__(self, repo: RepositorioEmpleados):
        self.repo = repo

    def generar_nomina(self, aniomes: str) -> Nomina:
        id_ = int(datetime.now().timestamp())
        nomina = Nomina(id_, aniomes)

        empleados = self.repo.consult()
        for i, emp in enumerate(empleados, start=1):
            sueldo = emp.sueldo
            bono = Nomina.BONO
            prestamo = Nomina.PRESTAMO
            iess = round(sueldo * 0.0945, 2)
            tot_ing = sueldo + bono
            tot_des = iess + prestamo
            neto = tot_ing - tot_des

            detalle = DetalleNomina(i, emp, sueldo, bono, prestamo, tot_ing, iess, tot_des, neto)
            nomina.add_detalle(detalle)

        JsonFile(f"nomina_{aniomes}.json").save(nomina.to_dict())
        return nomina
