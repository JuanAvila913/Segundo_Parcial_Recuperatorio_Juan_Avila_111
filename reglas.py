Reglas = {
    
    # TIPO 1: Solo chequeos de verdadero/falso sobre lo precalculado en 'c'
    "booleanas_puras": [
        {
            "mensaje": "⚠ -Atención urgente.",
            "condiciones": {"estado_critico": True, "dolor_alto": True}
        },
        {
            "mensaje": "⚠ -Posible afección respiratoria.",
            "condiciones": {"posible_infeccion": True, "resp_agitada": True}
        },
        {
            "mensaje": "⚠ -Evaluar oxigenación",
            "condiciones": {"resp_dolorosa": True, "taquicardia": True}
        },
        {
            "mensaje": "⚠ -Posible afeccion respiratoria",
            "condiciones": {"posible_infeccion": True, "dolor_alto": True}
        },
        {
            "mensaje": "⚠ -Control cardiovascular",
            "condiciones": {"riesgo_cardiovascular": True}
        },
        {
            "mensaje": "⚠ -Fiebre alta con taquicardia en paciente mayor.\n Se recomienda evaluación médica urgente.",
            "condiciones": {"estado_critico": True, "riesgo_edad": True}
        },
        # Abrimos el "OR" de dolor crítico en dos combinaciones booleanas directas
        {
            "mensaje": "⚠ -Dolor crítico acompañado de signos vitales alterados.\nSe recomienda atención médica urgente.",
            "condiciones": {"dolor_extremo": True, "fiebre": True}
        },
        {
            "mensaje": "⚠ -Dolor crítico acompañado de signos vitales alterados.\nSe recomienda atención médica urgente.",
            "condiciones": {"dolor_extremo": True, "taquicardia": True}
        }
    ],

    # TIPO 2: Rangos numéricos continuos basados en métricas crudas de 'p' (Estilo IMC)
    "rangos_numericos": [
        {
            "mensaje": "✔ -Temperatura normal",
            "condiciones": "temperatura", "min": 36.0, "max": 37.5
        }
    ],

    # TIPO 3: Mixtas (Combinan filtros de rangos numéricos o textos de 'p' con booleanos de 'c')
    "mixtas": [
        {
            "mensaje": "△ -Condiciones leves control ambulatorio.",
            "condiciones_c": {"fiebre": False},
            "limites_p": {
                "dolor": {"min": 0, "max": 3},
                "presion": {"min": 0, "max": 139}
            }
        },
        {
            "mensaje": "⚠ -Posible problema mayor",
            "condiciones_c": {"fiebre": True, "presion_alta": True},
            "limites_p": {
                "edad": {"min": 66, "max": 150}
            }
        },
        {
            "mensaje": "⚠ -Paciente pediátrico con fiebre",
            "condiciones_c": {"fiebre": True},
            "limites_p": {
                "edad": {"min": 0, "max": 12}
            }
        },
        {
            "mensaje": "△ -Posible problema digestivo",
            "condiciones_c": {},
            "limites_p": {
                "dolor": {"min": 0, "max": 5}
            },
            
            "texto_p": {
                "vomitos": ["s", "si", "sí"]
            }
        }
    ]
}