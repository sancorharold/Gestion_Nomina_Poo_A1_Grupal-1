from datetime import datetime
from .repository import JsonEmpleadoRepository
from .generator import GeneradorNomina
from .stats import EstadisticasNomina
from .models import Empleado

def mostrar_menu():
    print("==== MENÚ NOMINA ====")
    print("1. Crear empleado")
    print("2. Consultar empleados")
    print("3. Generar nómina actual")
    print("4. Ver estadísticas")
    print("5. Salir")

def run():
    repo = JsonEmpleadoRepository()
    gen = GeneradorNomina(repo)
    nomina_actual = None

    while True:
        mostrar_menu()
        op = input("Opción: ")
        if op == "1":
            cedula = input("Cédula: ")
            nombre = input("Nombre: ")
            sueldo = float(input("Sueldo: "))
            dep = input("Departamento: ")
            cargo = input("Cargo: ")
            repo.create(Empleado(cedula, nombre, sueldo, dep, cargo))
        elif op == "2":
            for e in repo.consult():
                print(e)
        elif op == "3":
            aniomes = datetime.now().strftime("%Y%m")
            nomina_actual = gen.generar_nomina(aniomes)
            print("Nómina generada.")
        elif op == "4":
            if nomina_actual:
                print("Total empleados:", EstadisticasNomina.total_empleados(nomina_actual))
                print("Total neto:", EstadisticasNomina.total_neto(nomina_actual))
                print("Promedio sueldos:", EstadisticasNomina.promedio_sueldos(nomina_actual))
            else:
                print("Primero genera una nómina.")
        elif op == "5":
            break
