from colorama import *
from datetime import *
from validaciones import normalizar_texto
import msvcrt

def ingresar_password(mensaje):
    print(mensaje, end="", flush=True)

    password = ""

    while True:
        tecla = msvcrt.getch()

        if tecla in (b"\r", b"\n"):
            print()
            break
        elif tecla == b"\x08":
            if len(password) > 0:
                password = password[:-1]
                print("\b \b", end="", flush=True)
        else:
            letra = tecla.decode("utf-8", errors="ignore")
            if letra != "":
                password += letra
                print("*", end="", flush=True)

    return password


def respiracion_texto(respiracion):
    opciones = {1: "Normal", 2: "Agitada", 3: "Irregular", 4: "Con dolor"}
    return opciones.get(respiracion, "Desconocida")


def mostrar_menu(estadisticas, usuario_logueado):
    ancho = 35
    hora = datetime.now().strftime("%H:%M:%S")

    print(f"┌{'─' * ancho}┐")
    print(f"│ {Fore.RED} {'✙ MEDICPY':<{ancho - 3}} {Style.RESET_ALL}│ ")
    print(f"│ {Fore.YELLOW}◴ {hora:<{ancho - 3}}{Style.RESET_ALL}│")
    print(f"│  {'Bienvenido!':<33}│")
    print(f"│  Usuario: {usuario_logueado['usuario']:<24}│")
    print(f"│  Rol: {usuario_logueado['rol']:<28}│")
    print(f"└{'─' * ancho}┘")

    print(f"┌{'─' * ancho}┐")
    print(f"│  {'Cantidad de pacientes':<9} →  {estadisticas['pacientes']:<8}│")
    print(f"├{'─' * ancho}┤")
    print(f"│  {'Pediatria Urgencia':<9} →  {estadisticas['casos_criticos_pediatricos']:<11}│")
    print(f"│  {'Guardia urgencia':<9} →  {estadisticas['casos_criticos']:<13}│")
    
    if usuario_logueado["rol"] == "admin":
        print(f"│ {Fore.GREEN} {'3'} →  {'Administrar médicos':<27} {Style.RESET_ALL}│")
        print(f"│ {Fore.GREEN} {'4'} →  {'Todos los pacientes':<27} {Style.RESET_ALL}│")
        print(f"│ {Fore.GREEN} {'5'} →  {'Buscar paciente por ID':<27} {Style.RESET_ALL}│")
        print(f"│ {Fore.GREEN} {'6'} →  {'Imprimir ficha (archivo)':<27} {Style.RESET_ALL}│")
    else:
        print(f"│ {Fore.GREEN} {'3'} →  {'Mis pacientes':<27} {Style.RESET_ALL}│")
        print(f"│ {Fore.GREEN} {'4'} →  {'Buscar paciente por ID':<27} {Style.RESET_ALL}│")
        print(f"│ {Fore.GREEN} {'5'} →  {'Imprimir ficha (archivo)':<27} {Style.RESET_ALL}│")
    
    print(f"└{'─' * ancho}┘")

    print(f"┌{'─' * ancho}┐")
    print(f"│ {Fore.GREEN} {'1'} →  {'Archivo de pacientes':<27} {Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN} {'2'} →  {'Estadisticas':<27} {Style.RESET_ALL}│")
    print(f"└{'─' * ancho}┘")


def mostrar_opciones(titulo, opciones):
    ancho = 34
    hora = datetime.now().strftime("%H:%M:%S")

    print(f"┌{'─' * ancho}┐")
    print(f"│ {Fore.RED}✙ {titulo:<{ancho - 3}}{Style.RESET_ALL}│")
    print(f"│ {Fore.YELLOW}◴ {hora:<{ancho - 3}}{Style.RESET_ALL}│")
    if len(opciones) > 0:
        print(f"├{'─' * ancho}┤")
        for i in range(len(opciones)):
            print(f"│ {Fore.GREEN}|-[{i + 1}] {opciones[i]:<{ancho - 7}}{Style.RESET_ALL}│")
    print(f"└{'─' * ancho}┘")


def ficha_medica(paciente, ancho=36):
    print(f"┌{'─' * ancho}┐")
    print(f"│ {Fore.RED}{'✙ MEDICPY':<35}{Style.RESET_ALL}│")
    print(f"├{'─' * ancho}┤")
    print(f"│ {Fore.GREEN}{'Doctor':<12} →  {paciente['doctor']:<19}{Style.RESET_ALL}│")
    print(f"├{'─' * ancho}┤")
    print(f"│ {Fore.GREEN}{'Paciente':<12} →  {paciente['nombre']:<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Edad':<12} →  {paciente['edad']:<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Genero':<12} →  {paciente['genero']:<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Sangre':<12} →  {paciente['sangre']:<19}{Style.RESET_ALL}│")
    print(f"├{'─' * ancho}┤")
    print(f"│ {Fore.GREEN}{'Medicación':<12} →  {paciente['medicamentos']:<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Respiración':<12} →  {respiracion_texto(paciente['respiracion']):<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Presión':<12} →  {paciente['presion']:<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Temperatura':<12} →  {paciente['temperatura']:<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Dolor':<12} →  {paciente['dolor']:<19}{Style.RESET_ALL}│")
    print(f"│ {Fore.GREEN}{'Frecuencia':<12} →  {paciente['frecuencia_cardiaca']:<19}{Style.RESET_ALL}│")
    print(f"└{'─' * ancho}┘")


def imprimir_ficha(titulo, etiquetas, valores, ancho=36):
    print(f"┌{'─' * ancho}┐")
    print(f"│ {Fore.RED} {'✙ MEDICPY':<{ancho - 3}} {Style.RESET_ALL}│ ")
    print(f"├{'─' * ancho}┤")
    print(f"│  {titulo:<34}│")
    print(f"├{'─' * ancho}┤")
    for i in range(len(etiquetas)):
        print(f"│  {etiquetas[i]:<9} →  {str(valores[i]):<21}│")
    print(f"└{'─' * ancho}┘")


def preguntar_volver():
    volver = normalizar_texto(input(Fore.YELLOW + "|>volver? (s/n): " + Style.RESET_ALL))
    if volver != "s":
        print(Fore.YELLOW + "|>Saliendo..." + Style.RESET_ALL)
        return False
    return True


def imprimir_tabla_pacientes(lista_pacientes, mostrar_doctor=True):
    if mostrar_doctor:
        print(f"{Fore.GREEN}{'N°':<4}{'ID':<7}{'Nombre':<24}{'Edad':<6}{'Doctor':<16}{'Ingreso':<8}{Style.RESET_ALL}")
        print("-" * 65)
    else:
        print(f"{Fore.GREEN}{'N°':<4}{'ID':<7}{'Nombre':<24}{'Edad':<6}{'Ingreso':<8}{Style.RESET_ALL}")
        print("-" * 49)

    numero = 0
    for paciente in lista_pacientes:
        numero += 1
        nombre_completo = paciente["nombre"] + " " + paciente["apellido"]
        if mostrar_doctor:
            print(f"{numero:<4}{paciente['id']:<7}{nombre_completo:<24}{paciente['edad']:<6}{paciente['doctor']:<16}{paciente['ingreso']:<8}")
        else:
            print(f"{numero:<4}{paciente['id']:<7}{nombre_completo:<24}{paciente['edad']:<6}{paciente['ingreso']:<8}")

    return numero


def imprimir_tabla_medicos(medicos, pacientes):
    print(f"{Fore.GREEN}{'N°':<4}{'Usuario':<20}{'Pacientes asignados':<20}{Style.RESET_ALL}")
    print("-" * 44)

    numero = 0
    for medico in medicos:
        numero += 1

        cantidad_pacientes = 0
        for paciente in pacientes:
            if paciente["doctor"] == medico["usuario"]:
                cantidad_pacientes += 1

        print(f"{numero:<4}{medico['usuario']:<20}{cantidad_pacientes:<20}")

    return numero


def graficar_barra(nombre, cantidad, total, color=""):
    if cantidad > 0:
        porcentaje = (cantidad / total) * 100
        largo_barra = 30
        lleno = int((porcentaje / 100) * largo_barra)
        vacio = largo_barra - lleno
        barra = "█" * lleno + "░" * vacio
        print(f"{color}{nombre}: {cantidad} {porcentaje:.1f}%{Style.RESET_ALL}")
        print(f"{color}|{barra}|{Style.RESET_ALL}")
