import os
from abc import ABC, abstractmethod
from typing import List, Optional
from .models import Empleado
from .utils import JsonFile

class RepositorioEmpleados(ABC):
    @abstractmethod
    def create(self, empleado: Empleado): ...
    @abstractmethod
    def update(self, cedula: str, nuevo: dict): ...
    @abstractmethod
    def delete(self, cedula: str): ...
    @abstractmethod
    def consult(self, cedula: Optional[str] = None) -> List[Empleado]: ...

class JsonEmpleadoRepository(RepositorioEmpleados):
    def __init__(self, path: str = "empleados.json"):
        self.file = JsonFile(path)
        if not os.path.exists(path):
            self.file.save([])

    def create(self, empleado: Empleado):
        datos = self.file.read()
        if any(e.get("cedula") == empleado.cedula for e in datos):
            raise ValueError("Empleado ya existe")
        datos.append(empleado.getJson())
        self.file.save(datos)

    def update(self, cedula: str, nuevo: dict):
        datos = self.file.read()
        for i, e in enumerate(datos):
            if e["cedula"] == cedula:
                datos[i].update(nuevo)
                self.file.save(datos)
                return True
        return False

    def delete(self, cedula: str):
        datos = self.file.read()
        new = [e for e in datos if e["cedula"] != cedula]
        if len(new) == len(datos):
            return False
        self.file.save(new)
        return True

    def consult(self, cedula: Optional[str] = None) -> List[Empleado]:
        datos = self.file.read()
        if cedula:
            datos = [d for d in datos if d["cedula"] == cedula]
        return [Empleado(**d) for d in datos]
