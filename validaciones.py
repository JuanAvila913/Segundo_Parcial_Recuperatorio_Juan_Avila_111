import random


def pasar_minuscula(letra):
    minusculas = {
        "A": "a", "B": "b", "C": "c", "D": "d", "E": "e", "F": "f", "G": "g",
        "H": "h", "I": "i", "J": "j", "K": "k", "L": "l", "M": "m", "N": "n",
        "O": "o", "P": "p", "Q": "q", "R": "r", "S": "s", "T": "t", "U": "u",
        "V": "v", "W": "w", "X": "x", "Y": "y", "Z": "z", "Í": "í"
    }

    if letra in minusculas:
        return minusculas[letra]

    return letra


def pasar_mayuscula(letra):
    mayusculas = {
        "a": "A",
        "b": "B",
        "o": "O"
    }

    if letra in mayusculas:
        return mayusculas[letra]

    return letra


def normalizar_texto(texto):
    resultado = ""
    for letra in texto:
        if letra != " ":
            resultado += pasar_minuscula(letra)
    return resultado


def normalizar_sangre(sangre):
    resultado = ""
    for letra in sangre:
        if letra != " ":
            resultado += pasar_mayuscula(letra)
    return resultado


def generar_id(idpacientes):
    id = random.randint(1000, 9999)
    while id in idpacientes:
        id = random.randint(1000, 9999)
    return id


def es_entero(cadena):
    if cadena == "":
        return False
    for c in cadena:
        if c < "0" or c > "9":
            return False
    return True


def es_decimal(cadena):
    puntos = 0
    if cadena == "":
        return False
    for c in cadena:
        if c == ".":
            puntos += 1
            if puntos > 1:
                return False
        elif c < "0" or c > "9":
            return False
    return True
