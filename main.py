from colorama import *
from datetime import *
import sys
from datos import *
from validaciones import es_entero, normalizar_texto
from interfaz import mostrar_menu, mostrar_opciones, ficha_medica, imprimir_ficha, preguntar_volver, graficar_barra
from clinica import condiciones, recomendaciones
from pacientes import *
from estadisticas import calculos_totales, es_caso_critico, es_caso_critico_pediatrico
from persistencia import guardar_datos, cargar_datos
from usuarios import *
from reglas import *

sys.stdout.reconfigure(encoding="utf-8")
init(autoreset=True)
ancho = 36
bandera = True

datos = cargar_datos()

if datos:
    pacientes = datos["pacientes"]
    estadisticas = datos["estadisticas"]
else:
    pacientes = []
    estadisticas = crear_estadisticas_vacias()

idpacientes = []
for paciente in pacientes:
    idpacientes.append(paciente["id"])

usuarios = cargar_usuarios()

usuario_logueado = None

while usuario_logueado is None:

    mostrar_opciones("Inicio de sesion",["Login","Register"])

    opcion_str = input("seleccione una opcion: ")

    while not es_entero(opcion_str) or int(opcion_str) < 1 or int(opcion_str) > 2:
        print(f"{Back.RED} |⚠ -Ingrese una opcion valida [1,2]. {Style.RESET_ALL}")
        opcion_str = input("seleccione una opcion: ")

    opcion = int(opcion_str)

    if opcion == 1:
        usuario_logueado = login(usuarios)
        if usuario_logueado is None:
            print("usuario o contraseña incorrecto.")
    elif opcion == 2:
        registrar_medico(usuarios)



# Entradas...
while bandera:

    mostrar_menu(estadisticas, usuario_logueado)

    operacion_str = input(Fore.GREEN + "|>Que operacion desea realizar: " + Style.RESET_ALL)

    if usuario_logueado["rol"] == "admin":
        max_opcion = 6
    else:
        max_opcion = 5

    while not es_entero(operacion_str) or int(operacion_str) < 1 or int(operacion_str) > max_opcion:
        print(f"{Back.RED} |⚠ -Ingrese una opcion valida del menu. {Style.RESET_ALL}")
        operacion_str = input(Fore.GREEN + "|>Que operacion desea realizar: " + Style.RESET_ALL)
    operacion = int(operacion_str)

    if operacion == 1:
        paciente = datos_paciente(idpacientes, pacientes,usuario_logueado)

        cond = condiciones(paciente)

        # Casos críticos generales
        if es_caso_critico(cond):
            estadisticas["casos_criticos"] += 1
        # Casos críticos pediátricos
        if es_caso_critico_pediatrico(paciente, cond):
            estadisticas["casos_criticos_pediatricos"] += 1

        calculos_totales(paciente, estadisticas)

        guardar_datos(pacientes, estadisticas)
        
        recomendaciones(paciente, Reglas, ancho)

        ficha_medica(paciente, ancho)

        continuar = normalizar_texto(input(Fore.GREEN + f"|>Desea realizar otro archivo? (s/n): " + Style.RESET_ALL))

        if continuar != "s":
            print(Fore.YELLOW + f"|>Saliendo..." + Style.RESET_ALL)
            break

    elif operacion == 2:

        mostrar_opciones("Operaciones", ["Cantidad de generos", "Tipos de sangre", "Estadisticas Generales"])

        estadisticas_str = input(Fore.GREEN + f"Que gráfico quiere ver [1,2,3]: " + Style.RESET_ALL)

        while not es_entero(estadisticas_str) or int(estadisticas_str) < 1 or int(estadisticas_str) > 3:
            print(f"{Back.RED} |⚠ -Ingrese una opcion valida [1,2,3]. {Style.RESET_ALL}")
            estadisticas_str = input(Fore.GREEN + "Que gráfico quiere ver [1,2,3]: " + Style.RESET_ALL)

        opcion = int(estadisticas_str)

        if opcion == 1:
            # Generos
            total = estadisticas["masculinos"] + estadisticas["femeninos"]

            if total == 0:
                print(f"{Back.RED} |⚠ -No hay datos para graficar... {Style.RESET_ALL}")
            else:
                mostrar_opciones("Generos", [])
                graficar_barra("Masculinos", estadisticas["masculinos"], total, Fore.BLUE)
                graficar_barra("Femeninos", estadisticas["femeninos"], total, Fore.MAGENTA)

                if not preguntar_volver():
                    bandera = False
                continue

        elif opcion == 2:
            # Sangres
            sangre = estadisticas["sangre"]
            total = sum(sangre.values())

            if total == 0:
                print(f"{Back.RED} |⚠ -No hay datos para graficar... {Style.RESET_ALL}")
            else:
                mostrar_opciones("Sangre", [])
                for tipo, cantidad in sangre.items():
                    graficar_barra(tipo, cantidad, total)

                if not preguntar_volver():
                    bandera = False
                continue

        elif opcion == 3:

            mostrar_opciones("Estadisticas", ["Casos Criticos", "Casos Leves ", "Promedios en guardia "])

            casos_str = input(Fore.GREEN + f"|>Que estadisticas presisas ver: " + Style.RESET_ALL)

            while not es_entero(casos_str) or int(casos_str) < 1 or int(casos_str) > 3:
                print(f"{Back.RED} |⚠ -Ingrese una opcion valida [1,2,3]. {Style.RESET_ALL}")
                casos_str = input(Fore.GREEN + "|>Que estadisticas presisas ver: " + Style.RESET_ALL)

            casos = int(casos_str)

            if casos == 1:

                mostrar_opciones("Casos Criticos", ["Mayor temperatura", "Mayor presion", "Mayor Dolor", "Mayor frecuencia cardíaca"])

                caso_critico = input(Fore.GREEN + f"|>Que caso critico desea ver: " + Style.RESET_ALL)
                while not es_entero(caso_critico) or int(caso_critico) < 1 or int(caso_critico) > 4:
                    print(f"{Back.RED} |⚠ -Ingrese una opcion valida [1,2,3,4]. {Style.RESET_ALL}")
                    caso_critico = input(Fore.GREEN + "|>Que caso critico desea ver: " + Style.RESET_ALL)

                metricas = {"1": ("temperatura", "Temp", "°C"), "2": ("presion", "Presion", ""), "3": ("dolor", "Dolor", ""), "4": ("frecuencia_cardiaca", "F.Cardiaca", "")}
                metrica, etiqueta, unidad = metricas[caso_critico]

                if estadisticas["pacientes"] == 0:
                    print(f"{Back.RED} |⚠ -No hay datos para mostrar... {Style.RESET_ALL}")
                    continue

                m = estadisticas["maximos"][metrica]
                etiquetas = ["Ingreso", "Nombre", "Edad", "Genero", etiqueta]
                valores = [m["ingreso"], m["nombre"], f'{m["edad"]} años', m["genero"], f'{m["valor"]} {unidad} ⚠ ']

                imprimir_ficha(f"Mayor {normalizar_texto(etiqueta)}", etiquetas, valores, ancho)

                if not preguntar_volver():
                    bandera = False
                continue

            elif casos == 2:

                mostrar_opciones("Casos Leves", ["Menor temperatura", "Menor presion", "Menor Dolor", "Menor frecuencia cardíaca"])

                caso_leve = input(Fore.GREEN + f"|>Que caso desea ver: " + Style.RESET_ALL)
                while not es_entero(caso_leve) or int(caso_leve) < 1 or int(caso_leve) > 4:
                    print(f"{Back.RED} |⚠ -Ingrese una opcion valida [1,2,3,4]. {Style.RESET_ALL}")
                    caso_leve = input(Fore.GREEN + "|>Que caso desea ver: " + Style.RESET_ALL)

                metricas = {"1": ("temperatura", "Temp"), "2": ("presion", "Presion"), "3": ("dolor", "Dolor"), "4": ("frecuencia_cardiaca", "F.Cardiaca")}
                metrica, etiqueta = metricas[caso_leve]

                if estadisticas["pacientes"] == 0:
                    print(f"{Back.RED} |⚠ -No hay datos para mostrar... {Style.RESET_ALL}")
                    continue

                m = estadisticas["minimos"][metrica]
                etiquetas = ["Ingreso", "Nombre", "Edad", "Genero", etiqueta]
                valores = [m["ingreso"], m["nombre"], f'{m["edad"]} años', m["genero"], f'{m["valor"]} ⚠ ']

                imprimir_ficha(f"Minimo {normalizar_texto(etiqueta)}", etiquetas, valores, ancho)

                if not preguntar_volver():
                    bandera = False
                continue

            elif casos == 3:
                if estadisticas["pacientes"] > 0:
                    n = estadisticas["pacientes"]
                    sumas = estadisticas["sumas"]

                    etiquetas = ["Temperatura", "Presion", "Edades", "Frecuencia", "Dolor"]
                    valores = [
                        str(sumas["temperatura"] / n),
                        str(sumas["presion"] / n),
                        f'{int(sumas["edades"] / n)} años',
                        str(sumas["frecuencia_cardiaca"] / n),
                        str(sumas["dolor"] / n),
                    ]

                    imprimir_ficha("Promedios Generales", etiquetas, valores, ancho)
                else:
                    print(f"{Back.RED} |⚠ -No hay pacientes ingresados. {Style.RESET_ALL}")
    elif operacion == 3 and usuario_logueado["rol"] == "admin":
        
        mostrar_opciones(
            "Administrador",
            [
                "Ver medicos",
                "Eliminar medico",
                "Volver"
            ]
        )

        opcion_admin = input("Selecione una opcion: ")
        
        while not es_entero(opcion_admin) or int(opcion_admin) < 1 or int(opcion_admin) > 3:
            print(f"{Back.RED} |⚠ -Ingrese una opcion valida [1,2,3]. {Style.RESET_ALL}")
            opcion_admin = input("Selecione una opcion: ")

        opcion_admin = int(opcion_admin)

        if opcion_admin == 1:
            mostrar_medicos(usuarios, pacientes)

        elif opcion_admin == 2:
            eliminar_medico(usuarios, pacientes, estadisticas)

        elif opcion_admin == 3:
            pass


    elif operacion == 3 and usuario_logueado["rol"] == "medico":
        mostrar_mis_pacientes(usuario_logueado, pacientes, estadisticas)

    elif operacion == 4 and usuario_logueado["rol"] == "admin":
        mostrar_todos_los_pacientes(pacientes, estadisticas)
        
    elif operacion == 4 and usuario_logueado["rol"] == "medico":
        paciente_encontrado = buscar_paciente_por_id(pacientes, usuario_logueado)
        if paciente_encontrado:
            ficha_medica(paciente_encontrado, ancho)

    elif operacion == 5 and usuario_logueado["rol"] == "admin":
        paciente_encontrado = buscar_paciente_por_id(pacientes, usuario_logueado)
        if paciente_encontrado:
            ficha_medica(paciente_encontrado, ancho)

    elif operacion == 5 and usuario_logueado["rol"] == "medico":
        imprimir_ficha_archivo(pacientes, usuario_logueado)

    elif operacion == 6 and usuario_logueado["rol"] == "admin":
        imprimir_ficha_archivo(pacientes, usuario_logueado)
        
    continuar_menu = normalizar_texto(input(Fore.GREEN + f"|>Desea realizar alguna otra operacion? (s/n): " + Style.RESET_ALL))
    if continuar_menu != "s":
        print(Fore.YELLOW + f"|>Saliendo..." + Style.RESET_ALL)
        bandera = False
