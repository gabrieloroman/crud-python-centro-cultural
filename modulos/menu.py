"""
Módulo encargado de la vista de los diferentes menúes dentro de la aplicación.
"""

from modulos import eventos, consultas, estadistica
import os

def mostrar_menu_principal():
    while True:
        os.system("cls")
        print("="*50)
        print("GESTIÓN DEL CENTRO CULTURAL - MENÚ PRINCIPAL".center(50))
        print("="*50)
        print("\n1. Gestionar Eventos")
        print("2. Consultar y filtrar eventos")
        print("3. Ver estadística")
        print("4. Salir")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            menu_eventos()
        elif opcion == "2":
            menu_consultas()
        elif opcion == "3":
            menu_estadistica()
        elif opcion == "4":
            print("\n¡Hasta luego!\n")
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una nueva opción.")

def menu_eventos():
    while True:
        os.system("cls")
        print("  GESTIONAR EVENTOS  ".center(50, "-"))
        print("\n1. Ver eventos agendados")
        print("2. Crear un nuevo evento")
        print("3. Modificar un evento")
        print("4. Eliminar un evento")
        print("5. Volver al menú principal")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            eventos.ver_eventos_total()
        elif opcion == "2":
            eventos.crear_evento()
        elif opcion == "3":
            eventos.modificar_evento()
        elif opcion == "4":
            eventos.eliminar_evento()
        elif opcion == "5":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una nueva opción.")

def menu_consultas():
    while True:
        os.system("cls")
        print("  CONSULTAS Y FILTROS  ".center(50, "-"))
        print("1. Ver eventos programados")
        print("2. Ver eventos pasados")
        print("3. Ver agenda del próximo mes")
        print("4. Filtrar eventos por salón")
        print("5. Filtrar eventos por tipo de evento")
        print("6. Filtrar eventos por fecha")
        print("7. Filtrar eventos por artista")
        print("8. Ver eventos cancelados")
        print("9. Volver al menú principal")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            consultas.mostrar_eventos_por_tiempo("programados")
        elif opcion == "2":
            consultas.mostrar_eventos_por_tiempo("pasados")
        elif opcion == "3":
            consultas.mostrar_eventos_por_tiempo("proximo_mes")
        elif opcion == "4":
            filtrar_por_salon()
        elif opcion == "5":
            filtrar_por_tipo()
        elif opcion == "6":
            consultas.filtrar_por_fecha()
        elif opcion == "7":
            consultas.filtrar_por_artista()
        elif opcion == "8":
            consultas.mostrar_eventos_cancelados()
        elif opcion == "9":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una nueva opción.")

def menu_estadistica():
    while True:
        os.system("cls")
        print("  REPORTES Y ESTADÍSTICAS  ".center(50, "-"))
        print("1. Evento con mayor asistencia")
        print("2. Porcentaje de asistencia por tipo de evento")
        print("3. Porcentaje de asistencia por salón")
        print("4. Volver al menú principal")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            estadistica.mostrar_evento_mayor_asistencia()
        elif opcion == "2":
            estadistica.mostrar_asistencia_por_tipo()
        elif opcion == "3":
            estadistica.mostrar_asistencia_por_salon()
        elif opcion == "4":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una nueva opción.")

def filtrar_por_salon():
    while True:
        os.system("cls")
        print("  MOSTRAR EVENTOS POR SALÓN  ".center(50, "-"))
        print("\n1. Ver eventos del salón A")
        print("2. Ver eventos del salón B")
        print("3. Ver eventos del salón C")
        print("4. Volver al menú anterior")

        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            consultas.mostrar_eventos_filtrados("salon", "a")
        elif opcion == "2":
            consultas.mostrar_eventos_filtrados("salon", "b")
        elif opcion == "3":
            consultas.mostrar_eventos_filtrados("salon", "c")
        elif opcion == "4":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una nueva opción.")

def filtrar_por_tipo():
    while True:
        os.system("cls")
        print("  MOSTRAR EVENTOS POR TIPO  ".center(50, "-"))
        print("\n1. Ver eventos de música")
        print("2. Ver eventos de teatro")
        print("3. Ver talleres")
        print("4. Ver festivales")
        print("5. Ver eventos de lectura")
        print("6. Ver charlas")
        print("7. Volver al menú anterior")

        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            consultas.mostrar_eventos_filtrados("tipo", "musica")
        elif opcion == "2":
            consultas.mostrar_eventos_filtrados("tipo", "teatro")
        elif opcion == "3":
            consultas.mostrar_eventos_filtrados("tipo", "taller")
        elif opcion == "4":
            consultas.mostrar_eventos_filtrados("tipo", "festival")
        elif opcion == "5":
            consultas.mostrar_eventos_filtrados("tipo", "lectura")
        elif opcion == "6":
            consultas.mostrar_eventos_filtrados("tipo", "charla")
        elif opcion == "7":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una nueva opción.")