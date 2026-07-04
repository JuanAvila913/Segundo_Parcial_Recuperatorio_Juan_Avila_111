from colorama import *
from validaciones import normalizar_texto, normalizar_sangre, es_entero, es_decimal, generar_id
from interfaz import mostrar_opciones
from estadisticas import recalcular_estadisticas
from persistencia import guardar_datos
from interfaz import mostrar_opciones, respiracion_texto, imprimir_tabla_pacientes
from clinica import condiciones
import os

def datos_paciente(idpacientes, pacientes, usuario_logueado):


    ingreso = input(Fore.GREEN + "|>Hora de ingreso 24HS: " + Style.RESET_ALL)
    nombre = input(Fore.GREEN + "|>Nombre del paciente: " + Style.RESET_ALL)
    apellido = input(Fore.GREEN + "|>Apellido: " + Style.RESET_ALL)

    while True:
        edad_str = input(Fore.GREEN + "|>Edad: " + Style.RESET_ALL)
        if es_entero(edad_str):
            edad = int(edad_str)
            if edad > 0:
                break
        print(f"{Back.RED} |⚠ -Ingrese una edad válida {Style.RESET_ALL}")

    genero = normalizar_texto(input(Fore.GREEN + "|-Género: (Femenino/Masculino/Otro): " + Style.RESET_ALL))
    sangre = normalizar_sangre(input(Fore.GREEN + "|-Tipo de Sangre: [A,B,AB,O][+ -]: " + Style.RESET_ALL))

    while True:
        kilos_str = input(Fore.GREEN + "|-Ingrese su peso: " + Style.RESET_ALL)
        if es_decimal(kilos_str) and float(kilos_str) > 0:
            kilos = float(kilos_str)
            break
        print(f"{Back.RED} |⚠ -¡Ingrese un peso válido! {Style.RESET_ALL}")

    while True:
        temperatura_str = input(Fore.YELLOW + "|Temperatura: " + Style.RESET_ALL)
        if es_decimal(temperatura_str) and 30 <= float(temperatura_str) <= 42:
            temperatura = float(temperatura_str)
            break
        print(f"{Back.RED} |⚠ -Temperatura inválida (debe estar entre 30 y 42 °C) {Style.RESET_ALL}")

    while True:
        frecuencia_str = input(Fore.YELLOW + "|Frecuencia cardíaca: " + Style.RESET_ALL)
        if es_decimal(frecuencia_str) and 30 <= float(frecuencia_str) <= 250:
            frecuencia_cardiaca = float(frecuencia_str)
            break
        print(f"{Back.RED} |⚠ -Frecuencia cardíaca inválida (debe estar entre 30 y 250 lpm) {Style.RESET_ALL}")

    while True:
        presion_str = input(Fore.YELLOW + "|Presión arterial: " + Style.RESET_ALL)
        if es_decimal(presion_str) and 40 <= float(presion_str) <= 300:
            presion = float(presion_str)
            break
        print(f"{Back.RED} |⚠ -Presión arterial inválida (debe estar entre 40 y 300 mmHg) {Style.RESET_ALL}")

    while True:
        dolor_str = input(Fore.YELLOW + "|Escala de dolor (0-10): " + Style.RESET_ALL)
        if es_entero(dolor_str) and 0 <= int(dolor_str) <= 10:
            dolor = int(dolor_str)
            break
        print(f"{Back.RED} |⚠ -Ingrese un valor válido {Style.RESET_ALL}")

    while True:
        tos = normalizar_texto(input(Fore.YELLOW + "|-¿Presenta tos? (sí/no): " + Style.RESET_ALL))
        if tos in ["s", "si", "sí", "n", "no"]:
            break

    while True:
        respiracion_str = input(Fore.YELLOW + """|-Respiración:
|   1. Normal
|   2. Agitada
|   3. Irregular
|   4. Dolor
|--> """ + Style.RESET_ALL)
        if es_entero(respiracion_str) and 1 <= int(respiracion_str) <= 4:
            respiracion = int(respiracion_str)
            break
        print(f"{Back.RED} |⚠ -Ingrese un valor entre 1 y 4 {Style.RESET_ALL}")

    while True:
        vomitos = normalizar_texto(input(Fore.YELLOW + "|-Vómitos: (sí/no): " + Style.RESET_ALL))
        if vomitos in ["s", "si", "sí", "n", "no"]:
            break

    while True:
        medicamentos = normalizar_texto(input(Fore.YELLOW + "|-Toma medicación? (sí/no): " + Style.RESET_ALL))
        if medicamentos in ["s", "si", "sí", "n", "no"]:
            break

    id_paciente = generar_id(idpacientes)
    idpacientes.append(id_paciente)

    paciente = {
        "id": id_paciente,
        "ingreso": ingreso,
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "genero": genero,
        "sangre": sangre,
        "kilos": kilos,
        "temperatura": temperatura,
        "frecuencia_cardiaca": frecuencia_cardiaca,
        "presion": presion,
        "dolor": dolor,
        "tos": tos,
        "respiracion": respiracion,
        "vomitos": vomitos,
        "medicamentos": medicamentos,
        "doctor": usuario_logueado["usuario"]
    }

    pacientes.append(paciente)
    return paciente

def mostrar_mis_pacientes(usuario_logueado, pacientes, estadisticas):

    mostrar_opciones("Mis pacientes", [])

    mis_pacientes = []
    for paciente in pacientes:
        if paciente["doctor"] == usuario_logueado["usuario"]:
            mis_pacientes.append(paciente)

    cantidad = imprimir_tabla_pacientes(mis_pacientes, mostrar_doctor=False)

    if cantidad == 0:
        print("No tiene pacientes registrados.")
        return

    respuesta = normalizar_texto(input(Fore.GREEN + "|>¿Desea modificar algún paciente? (s/n): " + Style.RESET_ALL))

    if respuesta != "s":
        return

    id_str = input(Fore.GREEN + "|>Ingrese el ID del paciente a modificar: " + Style.RESET_ALL)

    if not es_entero(id_str):
        print(f"{Back.RED} |⚠ -ID inválido {Style.RESET_ALL}")
        return

    id_buscado = int(id_str)
    paciente_encontrado = None

    for paciente in pacientes:
        if paciente["id"] == id_buscado and paciente["doctor"] == usuario_logueado["usuario"]:
            paciente_encontrado = paciente
            break

    if paciente_encontrado is None:
        print(f"{Back.RED} |⚠ -No se encontró un paciente con ese ID entre los suyos {Style.RESET_ALL}")
        return

    modificar_paciente(paciente_encontrado)

    nuevas_estadisticas = recalcular_estadisticas(pacientes)
    estadisticas.clear()
    estadisticas.update(nuevas_estadisticas)

    guardar_datos(pacientes, estadisticas)

    print(f"{Fore.GREEN}✓ Cambios guardados correctamente.{Style.RESET_ALL}")

def mostrar_todos_los_pacientes(pacientes, estadisticas):

    mostrar_opciones("Todos los pacientes", [])

    cantidad = imprimir_tabla_pacientes(pacientes, mostrar_doctor=True)

    if cantidad == 0:
        print("No hay pacientes registrados.")
        return

    respuesta = normalizar_texto(input(Fore.GREEN + "|>¿Desea modificar algún paciente? (s/n): " + Style.RESET_ALL))

    if respuesta != "s":
        return

    id_str = input(Fore.GREEN + "|>Ingrese el ID del paciente a modificar: " + Style.RESET_ALL)

    if not es_entero(id_str):
        print(f"{Back.RED} |⚠ -ID inválido {Style.RESET_ALL}")
        return

    id_buscado = int(id_str)
    paciente_encontrado = None

    for paciente in pacientes:
        if paciente["id"] == id_buscado:
            paciente_encontrado = paciente
            break

    if paciente_encontrado is None:
        print(f"{Back.RED} |⚠ -No se encontró ningún paciente con ese ID {Style.RESET_ALL}")
        return

    modificar_paciente(paciente_encontrado)

    nuevas_estadisticas = recalcular_estadisticas(pacientes)
    estadisticas.clear()
    estadisticas.update(nuevas_estadisticas)

    guardar_datos(pacientes, estadisticas)

    print(f"{Fore.GREEN}✓ Cambios guardados correctamente.{Style.RESET_ALL}")
    
def buscar_paciente_por_id(pacientes, usuario_logueado):

    id_str = input(Fore.GREEN + "|>Ingrese el ID del paciente: " + Style.RESET_ALL)

    if not es_entero(id_str):
        print(f"{Back.RED} |⚠ -ID inválido {Style.RESET_ALL}")
        return None

    id_buscado = int(id_str)

    for paciente in pacientes:
        if paciente["id"] == id_buscado:
            if usuario_logueado["rol"] == "admin" or paciente["doctor"] == usuario_logueado["usuario"]:
                return paciente
            else:
                print(f"{Back.RED} |⚠ -No tiene permiso para ver este paciente {Style.RESET_ALL}")
                return None

    print(f"{Back.RED} |⚠ -No se encontró ningún paciente con ese ID {Style.RESET_ALL}")
    return None

def modificar_paciente(paciente):

    while True:
        mostrar_opciones("Modificar paciente", [
            "Nombre", "Apellido", "Edad", "Género", "Tipo de sangre",
            "Peso", "Temperatura", "Frecuencia cardíaca", "Presión arterial",
            "Dolor", "Tos", "Respiración", "Vómitos", "Medicación", "Volver"
        ])

        opcion = input(Fore.GREEN + "|>Que campo desea modificar: " + Style.RESET_ALL)

        if not es_entero(opcion) or int(opcion) < 1 or int(opcion) > 15:
            print(f"{Back.RED} |⚠ -Opción inválida {Style.RESET_ALL}")
            continue

        opcion = int(opcion)

        if opcion == 15:
            break

        elif opcion == 1:
            paciente["nombre"] = input(Fore.GREEN + "|>Nuevo nombre: " + Style.RESET_ALL)

        elif opcion == 2:
            paciente["apellido"] = input(Fore.GREEN + "|>Nuevo apellido: " + Style.RESET_ALL)

        elif opcion == 3:
            while True:
                edad_str = input(Fore.GREEN + "|>Nueva edad: " + Style.RESET_ALL)
                if es_entero(edad_str) and int(edad_str) > 0:
                    paciente["edad"] = int(edad_str)
                    break
                print(f"{Back.RED} |⚠ -Ingrese una edad válida {Style.RESET_ALL}")

        elif opcion == 4:
            paciente["genero"] = normalizar_texto(input(Fore.GREEN + "|>Nuevo género: " + Style.RESET_ALL))

        elif opcion == 5:
            paciente["sangre"] = normalizar_sangre(input(Fore.GREEN + "|>Nuevo tipo de sangre: " + Style.RESET_ALL))

        elif opcion == 6:
            while True:
                kilos_str = input(Fore.GREEN + "|>Nuevo peso: " + Style.RESET_ALL)
                if es_decimal(kilos_str) and float(kilos_str) > 0:
                    paciente["kilos"] = float(kilos_str)
                    break
                print(f"{Back.RED} |⚠ -Ingrese un peso válido {Style.RESET_ALL}")

        elif opcion == 7:
            while True:
                temperatura_str = input(Fore.YELLOW + "|>Nueva temperatura: " + Style.RESET_ALL)
                if es_decimal(temperatura_str) and 30 <= float(temperatura_str) <= 42:
                    paciente["temperatura"] = float(temperatura_str)
                    break
                print(f"{Back.RED} |⚠ -Temperatura inválida (debe estar entre 30 y 42 °C) {Style.RESET_ALL}")

        elif opcion == 8:
            while True:
                frecuencia_str = input(Fore.YELLOW + "|>Nueva frecuencia cardíaca: " + Style.RESET_ALL)
                if es_decimal(frecuencia_str) and 30 <= float(frecuencia_str) <= 250:
                    paciente["frecuencia_cardiaca"] = float(frecuencia_str)
                    break
                print(f"{Back.RED} |⚠ -Frecuencia cardíaca inválida (debe estar entre 30 y 250 lpm) {Style.RESET_ALL}")

        elif opcion == 9:
            while True:
                presion_str = input(Fore.YELLOW + "|>Nueva presión arterial: " + Style.RESET_ALL)
                if es_decimal(presion_str) and 40 <= float(presion_str) <= 300:
                    paciente["presion"] = float(presion_str)
                    break
                print(f"{Back.RED} |⚠ -Presión arterial inválida (debe estar entre 40 y 300 mmHg) {Style.RESET_ALL}")

        elif opcion == 10:
            while True:
                dolor_str = input(Fore.YELLOW + "|>Nueva escala de dolor (0-10): " + Style.RESET_ALL)
                if es_entero(dolor_str) and 0 <= int(dolor_str) <= 10:
                    paciente["dolor"] = int(dolor_str)
                    break
                print(f"{Back.RED} |⚠ -Ingrese un valor válido {Style.RESET_ALL}")

        elif opcion == 11:
            while True:
                tos = normalizar_texto(input(Fore.YELLOW + "|>¿Presenta tos? (sí/no): " + Style.RESET_ALL))
                if tos in ["s", "si", "sí", "n", "no"]:
                    paciente["tos"] = tos
                    break

        elif opcion == 12:
            while True:
                respiracion_str = input(Fore.YELLOW + """|-Respiración:
|   1. Normal
|   2. Agitada
|   3. Irregular
|   4. Dolor
|--> """ + Style.RESET_ALL)
                if es_entero(respiracion_str) and 1 <= int(respiracion_str) <= 4:
                    paciente["respiracion"] = int(respiracion_str)
                    break
                print(f"{Back.RED} |⚠ -Ingrese un valor entre 1 y 4 {Style.RESET_ALL}")

        elif opcion == 13:
            while True:
                vomitos = normalizar_texto(input(Fore.YELLOW + "|>Vómitos: (sí/no): " + Style.RESET_ALL))
                if vomitos in ["s", "si", "sí", "n", "no"]:
                    paciente["vomitos"] = vomitos
                    break

        elif opcion == 14:
            while True:
                medicamentos = normalizar_texto(input(Fore.YELLOW + "|>Toma medicación? (sí/no): " + Style.RESET_ALL))
                if medicamentos in ["s", "si", "sí", "n", "no"]:
                    paciente["medicamentos"] = medicamentos
                    break

        print(f"{Fore.GREEN}✓ Campo actualizado correctamente.{Style.RESET_ALL}")

    return paciente

def generar_ficha_archivo(paciente):

    cond = condiciones(paciente)

    lineas = []
    lineas.append("MEDICPY")
    lineas.append("=" * 40)
    lineas.append(f"Doctor: {paciente['doctor']}")
    lineas.append("=" * 40)
    lineas.append("")
    lineas.append("Datos del paciente:")
    lineas.append(f"Nombre: {paciente['nombre']} {paciente['apellido']}")
    lineas.append(f"Edad: {paciente['edad']}")
    lineas.append(f"Genero: {paciente['genero']}")
    lineas.append(f"Sangre: {paciente['sangre']}")
    lineas.append(f"Peso: {paciente['kilos']} kg")
    lineas.append(f"Ingreso: {paciente['ingreso']}")
    lineas.append("")
    lineas.append("Signos vitales:")
    lineas.append(f"Temperatura: {paciente['temperatura']} °C")
    lineas.append(f"Frecuencia cardiaca: {paciente['frecuencia_cardiaca']}")
    lineas.append(f"Presion arterial: {paciente['presion']}")
    lineas.append(f"Dolor: {paciente['dolor']}")
    lineas.append(f"Tos: {paciente['tos']}")
    lineas.append(f"Respiracion: {respiracion_texto(paciente['respiracion'])}")
    lineas.append(f"Vomitos: {paciente['vomitos']}")
    lineas.append(f"Medicacion: {paciente['medicamentos']}")
    lineas.append("")
    lineas.append("Recomendaciones:")

    hay_recomendaciones = False
   

    if not hay_recomendaciones:
        lineas.append("- Sin recomendaciones particulares.")

    lineas.append("")
    lineas.append("")
    lineas.append("_______________________          _______________________")
    lineas.append("Firma del doctor                  Firma del paciente")

    nombre_archivo = f"ficha_{paciente['id']}.txt"

    escritorio = os.path.join(os.path.expanduser("~"), "OneDrive", "Escritorio")

    ruta_completa = os.path.join(escritorio, nombre_archivo)

    with open(ruta_completa, "w", encoding="utf-8") as archivo:
        for linea in lineas:
            archivo.write(linea + "\n")

    return ruta_completa


def imprimir_ficha_archivo(pacientes, usuario_logueado):

    if usuario_logueado["rol"] == "medico":
        mostrar_opciones("Mis pacientes", [])
        mis_pacientes = []
        for paciente in pacientes:
            if paciente["doctor"] == usuario_logueado["usuario"]:
                mis_pacientes.append(paciente)
        cantidad = imprimir_tabla_pacientes(mis_pacientes, mostrar_doctor=False)
        if cantidad == 0:
            print("No tiene pacientes registrados.")
            return
    else:
        mostrar_opciones("Todos los pacientes", [])
        cantidad = imprimir_tabla_pacientes(pacientes, mostrar_doctor=True)
        if cantidad == 0:
            print("No hay pacientes registrados.")
            return

    paciente_encontrado = buscar_paciente_por_id(pacientes, usuario_logueado)

    if paciente_encontrado is None:
        return

    nombre_archivo = generar_ficha_archivo(paciente_encontrado)

    print(f"{Fore.GREEN}✓ Ficha guardada en el archivo: {nombre_archivo}{Style.RESET_ALL}")