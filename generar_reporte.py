"""
4_generar_reporte.py
Genera un reporte diario de asistencia en formato CSV.
"""

import csv
from datetime import datetime

from database import reporte_diario


def generar_reporte(fecha=None):
    if fecha is None:
        fecha = datetime.now().strftime("%Y-%m-%d")

    datos = reporte_diario(fecha)

    nombre_archivo = f"reporte_asistencia_{fecha}.csv"
    with open(nombre_archivo, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["Codigo", "Apellidos", "Nombres", "Hora_registro"])
        escritor.writerows(datos)

    print(f"Reporte generado: {nombre_archivo}")
    print(f"Total de asistencias registradas el {fecha}: {len(datos)}")


if __name__ == "__main__":
    fecha_ingresada = input("Fecha a reportar (YYYY-MM-DD), Enter para hoy: ").strip()
    generar_reporte(fecha_ingresada if fecha_ingresada else None)