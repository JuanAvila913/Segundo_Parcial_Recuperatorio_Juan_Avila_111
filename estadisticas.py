from validaciones import normalizar_texto, normalizar_sangre
from datos import crear_estadisticas_vacias
from clinica import condiciones

def es_caso_critico(cond):
    return cond["estado_critico"] or cond["dolor_extremo"] or cond["presion_alta"]


def es_caso_critico_pediatrico(paciente, cond):
    return paciente["edad"] <= 12 and (cond["fiebre"] or cond["estado_critico"])

def _actualizar_maximo(metrica, paciente, estadisticas):
    registro = estadisticas["maximos"][metrica]
    valor_nuevo = paciente[metrica]
    if valor_nuevo > registro["valor"]:
        registro["valor"] = valor_nuevo
        registro["nombre"] = paciente["nombre"] + " " + paciente["apellido"]
        registro["genero"] = paciente["genero"]
        registro["edad"] = paciente["edad"]
        registro["ingreso"] = paciente["ingreso"]


def _actualizar_minimo(metrica, paciente, estadisticas):
    registro = estadisticas["minimos"][metrica]
    valor_nuevo = paciente[metrica]
    if estadisticas["pacientes"] == 0 or valor_nuevo < registro["valor"]:
        registro["valor"] = valor_nuevo
        registro["nombre"] = paciente["nombre"] + " " + paciente["apellido"]
        registro["genero"] = paciente["genero"]
        registro["edad"] = paciente["edad"]
        registro["ingreso"] = paciente["ingreso"]


def calculos_totales(paciente, estadisticas):

    genero = normalizar_texto(paciente["genero"])
    sangre = normalizar_sangre(paciente["sangre"])

    if genero in ["masculino", "m"]:
        estadisticas["masculinos"] += 1
    if genero in ["femenino", "f"]:
        estadisticas["femeninos"] += 1

    for metrica in ["temperatura", "presion", "dolor", "frecuencia_cardiaca"]:
        _actualizar_maximo(metrica, paciente, estadisticas)
        _actualizar_minimo(metrica, paciente, estadisticas)
        estadisticas["sumas"][metrica] += paciente[metrica]

    estadisticas["sumas"]["edades"] += paciente["edad"]

    if sangre in estadisticas["sangre"]:
        estadisticas["sangre"][sangre] += 1

    estadisticas["pacientes"] += 1

def recalcular_estadisticas(pacientes):
    estadisticas = crear_estadisticas_vacias()

    for paciente in pacientes:
            cond = condiciones(paciente)

            if es_caso_critico(cond):
                estadisticas["casos_criticos"] += 1

            if es_caso_critico_pediatrico(paciente, cond):
                estadisticas["casos_criticos_pediatricos"] += 1

            calculos_totales(paciente, estadisticas)

    return estadisticas