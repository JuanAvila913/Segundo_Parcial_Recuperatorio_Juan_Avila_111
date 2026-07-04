import copy

pacientes = []

idpacientes = []


def crear_estadisticas_vacias():
    return copy.deepcopy({
        "masculinos": 0,
        "femeninos": 0,
        "pacientes": 0,
        "casos_criticos": 0,
        "casos_criticos_pediatricos": 0,

        "maximos": {
            "temperatura":       {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
            "presion":           {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
            "dolor":             {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
            "frecuencia_cardiaca": {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
        },

        "minimos": {
            "temperatura":       {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
            "presion":           {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
            "dolor":             {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
            "frecuencia_cardiaca": {"valor": 0, "nombre": "", "genero": "", "edad": 0, "ingreso": ""},
        },

        "sumas": {
            "temperatura": 0,
            "presion": 0,
            "dolor": 0,
            "frecuencia_cardiaca": 0,
            "edades": 0,
        },

        "sangre": {
            "A+": 0, "A-": 0,
            "B+": 0, "B-": 0,
            "AB+": 0, "AB-": 0,
            "O+": 0, "O-": 0,
        },
    })


estadisticas = crear_estadisticas_vacias()