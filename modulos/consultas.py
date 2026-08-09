"""
Módulo que contiene las funciones destinadas a la segmentación de la vista de la agenda
en función del filtrado y la búsqueda por parte del usuario.
"""

from modulos.complementarias import cargar_datos, mostrar_data_en_tabla, cargar_datos_sin_cancelados, generar_pdf_eventos
from datetime import datetime, timedelta

def mostrar_eventos_por_tiempo(tiempo):
    """
    Filtra eventos según un intervalo de tiempo específico y los muestra en formato de tabla. Recibe un parámetro llamado 'tiempo', que es una cadena que indica el tipo de eventos que se mostrarán. La función devuelve 'None' si no hay eventos o si los eventos filtrados por el criterio de tiempo especificado están vacíos. Si hay eventos que cumplen los criterios, imprime la lista de eventos.
    """
    eventos = cargar_datos_sin_cancelados()
    if not eventos:
        print("\nNo hay eventos registrados.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    hoy = datetime.now().date()
    dentro_de_30_dias = hoy + timedelta(days=30)
    eventos_por_tiempo = []

    for evento in eventos:
        if not evento["fecha"]:
            print(f"Evento ID {evento['id']} no tiene fecha válida. Se omitirá.")
            continue

        fecha_evento = datetime.strptime(evento["fecha"], "%Y-%m-%d").date()
        
        if tiempo == "programados":
            if fecha_evento >= hoy:
                eventos_por_tiempo.append(evento)
        elif tiempo == "pasados":
            if fecha_evento < hoy:
                eventos_por_tiempo.append(evento)
        elif tiempo == "proximo_mes":
            if hoy < fecha_evento < dentro_de_30_dias:
                eventos_por_tiempo.append(evento)

    if not eventos_por_tiempo:
        print(f"\nNo hay eventos {tiempo.replace('_', ' ')}.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    titulo = f"\nLISTA DE EVENTOS {tiempo.upper().replace('_', ' ')}:"
    print(titulo)
    mostrar_data_en_tabla(eventos_por_tiempo)

    while True:
        exportar = input("\n¿Desea exportar la tabla a formato PDF? (S/N): ").lower()
        if exportar == "s":
            generar_pdf_eventos(eventos_por_tiempo, titulo)
            break
        elif exportar == "n":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese 'S' o 'N'.")

    input("Presione la tecla ENTER para continuar.")

def mostrar_eventos_filtrados(filtro, valor):
    """
    La función filtra eventos según un criterio específico y muestra los eventos filtrados en formato de tabla.
    El parámetro 'filtro' de la función se utiliza para especificar el atributo por el que se filtrarán los eventos. Es un str que representa la clave de los datos del evento que se desea filtrar.
    El parámetro 'valor' de la función representa el valor que se desea utilizar como criterio de filtro al buscar eventos. Este valor se compara con el campo especificado ('filtro') en cada evento para determinar si el evento debe incluirse en el filtro.
    La función devuelve 'None' si no hay eventos registrados, o si hay eventos que coinciden con los criterios del filtro, los muestra por consola en formato de tabla.
    """
    eventos = cargar_datos_sin_cancelados()

    if not eventos:
        print("\nNo hay eventos registrados.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    eventos_segun_filtro = []
    for evento in eventos:
        if evento[filtro].lower().__contains__(valor):
            eventos_segun_filtro.append(evento)

    titulo = "\nEVENTOS CONSULTADOS:"
    print(titulo)
    mostrar_data_en_tabla(eventos_segun_filtro)

    while True:
        exportar = input("\n¿Desea exportar la tabla a formato PDF? (S/N): ").lower()
        if exportar == "s":
            generar_pdf_eventos(eventos_segun_filtro, titulo)
            break
        elif exportar == "n":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese 'S' o 'N'.")

    input("Presione la tecla ENTER para continuar.")

def filtrar_por_fecha():
    """
    La función consulta al usuario la fecha para filtar y utiliza la función mostrar_eventos_filtrados() para filtrar, pasando como argumentos el str 'fecha' para iterar los valores de esa clave, y la fecha ingresada por el usuario para buscar coincidencias.
    """
    fecha = input("\nIngrese la fecha que desea consultar (AAAA-MM-DD): ").strip()
    mostrar_eventos_filtrados("fecha", fecha)

def filtrar_por_artista():
    """
    La función consulta el nombre del artista al usuario para filtar y utiliza la función mostrar_eventos_filtrados() para filtrar, pasando como argumentos el str 'artista' para iterar los valores de esa clave, y el nombre del artista ingresado por el usuario para buscar coincidencias.
    """
    artista = input("\nIngrese el nombre del artista que desea consultar: ").strip().lower()
    mostrar_eventos_filtrados("artista", artista)

def mostrar_eventos_cancelados():
    """
    La función muestra los eventos que han sido cancelados.
    """
    eventos = cargar_datos()

    if not eventos:
        print("\nNo hay eventos registrados.")
        input("Presione la tecla ENTER para continuar.")
        return

    eventos_cancelados = []

    for evento in eventos:
        if evento['cancelado'] is True:
            eventos_cancelados.append(evento)

    print("\nEVENTOS CANCELADOS:")
    mostrar_data_en_tabla(eventos_cancelados)
    input("Presione la tecla ENTER para continuar.")