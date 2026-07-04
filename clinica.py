from colorama import *
from validaciones import normalizar_texto
from reglas import *

def condiciones(paciente):
    dolor = paciente["dolor"]
    temperatura = paciente["temperatura"]
    frecuencia_cardiaca = paciente["frecuencia_cardiaca"]
    presion = paciente["presion"]
    edad = paciente["edad"]
    respiracion = paciente["respiracion"]
    tos = normalizar_texto(paciente["tos"])

    fiebre = temperatura >= 38
    taquicardia = frecuencia_cardiaca > 100
    presion_alta = presion > 140
    riesgo_edad = edad > 60
    dolor_alto = dolor >= 7
    dolor_extremo = dolor >= 9
    resp_agitada = respiracion == 2
    resp_dolorosa = respiracion == 4
    posible_infeccion = fiebre and tos in ["s", "si", "sí"]
    estado_critico = fiebre and taquicardia
    riesgo_cardiovascular = presion_alta and edad > 50

    return {
        "fiebre": fiebre,
        "taquicardia": taquicardia,
        "presion_alta": presion_alta,
        "riesgo_edad": riesgo_edad,
        "dolor_alto": dolor_alto,
        "dolor_extremo": dolor_extremo,
        "resp_agitada": resp_agitada,
        "resp_dolorosa": resp_dolorosa,
        "posible_infeccion": posible_infeccion,
        "estado_critico": estado_critico,
        "riesgo_cardiovascular": riesgo_cardiovascular,
    }


def cumple_condiciones_booleanas(c, condiciones_regla):
    for clave, valor_esperado in condiciones_regla.items():
        if c.get(clave) != valor_esperado:
            return False
    return True

def cumple_rangos_numericos(paciente, limites_regla):  
    for metrica, rangos in limites_regla.items():
        valor_paciente = paciente.get(metrica)
        if not (rangos["min"] <= valor_paciente <= rangos["max"]):
            return False
    return True

def evaluar_booleanas_puras(c, reglas_booleanas):
    alertas = []
    for regla in reglas_booleanas:
        if cumple_condiciones_booleanas(c, regla["condiciones"]):
            alertas.append(regla["mensaje"])
    return alertas

def evaluar_rangos_numericos(paciente, reglas_rangos):
    alertas = []
    for regla in reglas_rangos:
        # Usamos tu estructura donde 'condiciones' guarda el nombre de la métrica (ej. 'temperatura')
        metrica = regla["condiciones"]
        # Armamos un formato compatible temporal para el validador
        limites = {metrica: {"min": regla["min"], "max": regla["max"]}}
        
        if cumple_rangos_numericos(paciente, limites):
            alertas.append(regla["mensaje"])
    return alertas

def evaluar_mixtas(paciente, c, reglas_mixtas):
    alertas = []
    for regla in reglas_mixtas:
        se_cumple = True

        if "condiciones_c" in regla and regla["condiciones_c"]:
            if not cumple_condiciones_booleanas(c, regla["condiciones_c"]):
                se_cumple = False

        if se_cumple and "limites_p" in regla and regla["limites_p"]:
            if not cumple_rangos_numericos(paciente, regla["limites_p"]):
                se_cumple = False

        if se_cumple and "texto_p" in regla and regla["texto_p"]:
            for metrica, opciones_admitidas in regla["texto_p"].items():
                texto_paciente = normalizar_texto(paciente.get(metrica, ""))
                if texto_paciente not in opciones_admitidas:
                    se_cumple = False
                    break

        if se_cumple:
            alertas.append(regla["mensaje"])
            
    return alertas

evaluadores = [
            ("booleanas_puras", evaluar_booleanas_puras),
            ("rangos_numericos", evaluar_rangos_numericos),
            ("mixtas", evaluar_mixtas),
        ]

def evaluar_reglas_clasificadas(paciente, c, lista_reglas, evaluadores):
    """
    Coordina el flujo llamando a cada función especialista
    y unifica todas las alertas que dieron True.
    """
    alertas_totales = []
    for clave, evaluador in evaluadores:
        
        
        if clave in lista_reglas and lista_reglas[clave]:
            
            
            if clave == "booleanas_puras":
                alertas_totales += evaluador(c, lista_reglas[clave])
            elif clave == "rangos_numericos":
                alertas_totales += evaluador(paciente, lista_reglas[clave])
            else:  
                alertas_totales += evaluador(paciente, c, lista_reglas[clave])

    return alertas_totales


def recomendaciones(paciente, lista_reglas, ancho=36):
    print(f"┌{'─' * ancho}┐")
    print(f"│ {Fore.RED} {'✙ MEDICPY':<{ancho - 3}} {Style.RESET_ALL}│ ")
    print(f"│  {'Recomendaciones':<34}│")
    print(f"└{'─' * ancho}┘")

    c = condiciones(paciente)
    recomendación = evaluar_reglas_clasificadas(paciente, c, lista_reglas, evaluadores)
    for mensaje in recomendación:
        print(mensaje)

    return c