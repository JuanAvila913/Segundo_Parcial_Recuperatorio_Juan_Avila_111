import json
from os.path import exists

def guardar_datos(pacientes, estadisticas):
    datos = {
        "pacientes": pacientes,
        "estadisticas": estadisticas
    }

    with open("clinica.json", "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def cargar_datos():
    if exists("clinica.json"):
        with open("clinica.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)

    return None