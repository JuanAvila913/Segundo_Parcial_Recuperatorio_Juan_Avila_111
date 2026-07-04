import json
from colorama import *
from interfaz import mostrar_opciones, ingresar_password, imprimir_tabla_medicos
from persistencia import guardar_datos
from validaciones import es_entero, normalizar_texto

def cargar_usuarios():
    with open("usuarios.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return datos["usuarios"]


def guardar_usuarios(usuarios):
    datos = {
        "usuarios": usuarios
    }

    with open("usuarios.json", "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def registrar_medico(usuarios):
    usuario = normalizar_texto(input("Usuario: "))
    password = ingresar_password("Contraseña: ")

    for u in usuarios:
        if normalizar_texto(u["usuario"]) == usuario:
            print("El usuario a existe.")
            return
    
    nuevo_usuario = {
        "usuario": usuario,
        "password": password,
        "rol": "medico"
    }

    usuarios.append(nuevo_usuario)

    guardar_usuarios(usuarios)

    print("usuario creado con exito!.")

def login(usuarios):

    usuario = normalizar_texto(input("Usuario: "))
    password = ingresar_password("Contraseña: ")

    for u in usuarios:

        if normalizar_texto(u["usuario"]) == usuario and u["password"] == password:
            return u

    return None

def mostrar_medicos(usuarios, pacientes):

    mostrar_opciones("Médicos registrados", [])

    medicos = []
    for usuario in usuarios:
        if usuario["rol"] == "medico":
            medicos.append(usuario)

    cantidad = imprimir_tabla_medicos(medicos, pacientes)

    if cantidad == 0:
        print(f"{Fore.YELLOW}No hay médicos registrados.{Style.RESET_ALL}")

    print()

def eliminar_medico(usuarios, pacientes, estadisticas):

    mostrar_opciones("Médicos registrados", [])

    medicos = []
    for usuario in usuarios:
        if usuario["rol"] == "medico":
            medicos.append(usuario)

    cantidad = imprimir_tabla_medicos(medicos, pacientes)

    if cantidad == 0:
        print(f"{Fore.YELLOW}No hay médicos registrados.{Style.RESET_ALL}")
        return

    opcion = input(Fore.GREEN + "\n|>Seleccione el médico a eliminar: " + Style.RESET_ALL)

    while not es_entero(opcion) or int(opcion) < 1 or int(opcion) > len(medicos):
        print(f"{Back.RED} |⚠ -Opción inválida {Style.RESET_ALL}")
        opcion = input(Fore.GREEN + "|>Seleccione el médico a eliminar: " + Style.RESET_ALL)

    medico_eliminar = medicos[int(opcion) - 1]

    reasignar_pacientes(pacientes, medico_eliminar, usuarios)

    indice = 0

    while indice < len(usuarios):

        if usuarios[indice]["usuario"] == medico_eliminar["usuario"]:
            del usuarios[indice]
            guardar_usuarios(usuarios)
            guardar_datos(pacientes, estadisticas)
            print(f"\n{Fore.GREEN}✓ Médico eliminado correctamente.{Style.RESET_ALL}")
            break

        indice += 1

def reasignar_pacientes(pacientes, medico_viejo, usuarios):

    pacientes_del_medico = []
    for paciente in pacientes:
        if paciente["doctor"] == medico_viejo["usuario"]:
            pacientes_del_medico.append(paciente)

    if len(pacientes_del_medico) == 0:
        return

    otros_medicos = []
    for usuario in usuarios:
        if usuario["rol"] == "medico" and usuario["usuario"] != medico_viejo["usuario"]:
            otros_medicos.append(usuario)

    if len(otros_medicos) == 0:
        nuevo_doctor = "admin"
        print(f"{Fore.YELLOW}No hay otros médicos disponibles. Los pacientes se reasignarán al admin.{Style.RESET_ALL}")

    elif len(otros_medicos) == 1:
        nuevo_doctor = otros_medicos[0]["usuario"]
        print(f"{Fore.YELLOW}Los pacientes se reasignarán a {nuevo_doctor}.{Style.RESET_ALL}")

    else:
        nombres_medicos = []
        for medico in otros_medicos:
            nombres_medicos.append(medico["usuario"])

        mostrar_opciones("Reasignar pacientes a:", nombres_medicos)

        opcion = input("Seleccione el médico: ")

        while not es_entero(opcion) or int(opcion) < 1 or int(opcion) > len(otros_medicos):
            print("Opción inválida.")
            opcion = input("Seleccione el médico: ")

        nuevo_doctor = otros_medicos[int(opcion) - 1]["usuario"]

    for paciente in pacientes_del_medico:
        paciente["doctor"] = nuevo_doctor

    print(f"{Fore.GREEN}✓ {len(pacientes_del_medico)} paciente(s) reasignado(s) a {nuevo_doctor}.{Style.RESET_ALL}")