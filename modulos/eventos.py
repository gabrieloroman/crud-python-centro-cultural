"""
Módulo que contiene las funciones destinadas al alta, baja, visualización y modificación
de los eventos de la agenda.
"""

from modulos.complementarias import cargar_datos, guardar_datos, buscar_indice_por_id, obtener_proximo_id, mostrar_data_en_tabla, generar_pdf_eventos

def ver_eventos_total():
    """
    La función muestra una lista de eventos cargados desde la función cargar_datos().
    Devuelve por consola una tabla con la totalidad de los eventos.
    """
    eventos = cargar_datos()
    
    if not eventos:
        print("\nNo hay eventos registrados.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    titulo = "\nLISTA DE EVENTOS:"
    print(titulo)
    mostrar_data_en_tabla(eventos)

    while True:
        exportar = input("\n¿Desea exportar la tabla a formato PDF? (S/N): ").lower()
        if exportar == "s":
            generar_pdf_eventos(eventos, titulo)
            break
        elif exportar == "n":
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese 'S' o 'N'.")
    input("Presione la tecla ENTER para continuar.")

def crear_evento():
    """
    La función carga el listado de eventos y ofrece un formulario para crear un evento nuevo.
    Obtiene el ID de la función obtener_proximo_id(), y el resto de los valores se ingresan por input().
    El ingreso de fecha y salón es opcional para que pueda ser completado más adelante en caso de no poseer la información al momento de la creación del evento.
    Finalmente, actualiza el diccionario de eventos, guarda los datos a través de guardar_datos() y muestra por consola el evento creado.
    """
    print("\n" + "  AGREGAR NUEVO EVENTO  ".center(50, "-"))
    eventos = cargar_datos()
    nuevo_evento = {}

    id = obtener_proximo_id(eventos)
    
    while True:
        nombre = str(input("\nIngrese el nombre del evento: "))
        if nombre:
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese un nombre.")

    while True:
        artista = str(input("\nIngrese el nombre del artista: "))
        if artista:
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese un artista.")

    tipo = ""
    while True:
        categoria = str(input('''\nElija la categoría del evento:
        1. Música
        2. Teatro
        3. Taller
        4. Festival
        5. Lectura
        6. Charla
        Opción elegida: '''))

        if categoria == "1":
            tipo = "musica"
            break
        elif categoria == "2":
            tipo = "teatro"
            break
        elif categoria == "3":
            tipo = "taller"
            break
        elif categoria == "4":
            tipo = "festival"
            break
        elif categoria == "5":
            tipo = "lectura"
            break
        elif categoria == "6":
            tipo = "charla"
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una opción del 1 al 6.")

    salon = str(input("\nIngrese el salón en el que se desarrollará el evento (A, B o C): ")).capitalize()
    fecha = str(input("\nIngrese la fecha del evento (fortmato AAAA-MM-DD): "))
    
    nuevo_evento = {
        "id": id, 
        "nombre": nombre, 
        "artista": artista, 
        "tipo": tipo,
        "salon": salon,
        "fecha": fecha, 
        "cancelado": False,
        "asistencia": None
    }
    
    eventos.append(nuevo_evento)
    guardar_datos(eventos)
    print("\nNuevo evento agregado:")
    mostrar_data_en_tabla([nuevo_evento])
    input("Presione la tecla ENTER para continuar.")

def modificar_evento():
    """
    La función carga el listado de eventos, lo muestra por consola y pregunta al usuario el id del evento que desea modificar.
    A partir del ID, obtiene el índice del evento a través de la función buscar_indice_por_id() y muestra el evento a editar por consola.
    Se solicitan los valores de cada clave (con excepción del ID) a traves de input().
    Finalmente, actualiza el diccionario de eventos, guarda los datos a través de guardar_datos() y muestra por consola el evento modificado.
    """
    eventos = cargar_datos()

    if not eventos:
        print("\nNo hay eventos para modificar.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    ver_eventos_total()

    id_evento = int(input("\nIngrese el número de ID del evento a modificar: "))
    indice = buscar_indice_por_id(id_evento)
    
    if indice is None:
        print("\nError: No existe un evento con ese ID.")
        input("Presione la tecla ENTER para continuar.")
        return

    print("\nEditando el siguiente evento:")
    mostrar_data_en_tabla([eventos[indice]])

    nuevo_nombre = str(input("\nIngrese el nuevo nombre del evento (presione ENTER para mantener el nombre actual): "))
    if nuevo_nombre:
        eventos[indice]["nombre"] = nuevo_nombre

    nuevo_artista = str(input("\nIngrese el nuevo artista del evento (presione ENTER para mantener el actual): "))
    if nuevo_artista:
        eventos[indice]["artista"] = nuevo_artista

    categoria = str(input('''\nElija una nueva categoría de evento (presione ENTER para mantener la actual):
    1. Música
    2. Teatro
    3. Taller
    4. Festival
    5. Lectura
    6. Charla
    Opción elegida: '''))

    nuevo_tipo = ""
    while categoria:
        if categoria == "1":
            nuevo_tipo = "musica"
            break
        elif categoria == "2":
            nuevo_tipo = "teatro"
            break
        elif categoria == "3":
            nuevo_tipo = "taller"
            break
        elif categoria == "4":
            nuevo_tipo = "festival"
            break
        elif categoria == "5":
            nuevo_tipo = "lectura"
            break
        elif categoria == "6":
            nuevo_tipo = "charla"
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, seleccione una opción del 1 al 6 o presione la tecla ENTER para omitir.")

    if nuevo_tipo:
        eventos[indice]["tipo"] = nuevo_tipo
    
    nuevo_salon = str(input("\nIngrese el nuevo salón en el que se desarrollará el evento (A, B o C). Presione ENTER para mantener el salón actual: ")).capitalize()
    if nuevo_salon:
        eventos[indice]["salon"] = nuevo_salon
    
    nueva_fecha = str(input("\nIngrese la nueva fecha del evento (fortmato AAAA-MM-DD). Presione ENTER para mantener la fecha actual: "))
    if nueva_fecha:
        eventos[indice]["fecha"] = nueva_fecha

    while True:
        nuevo_cancelado = str(input("\n¿Ha sido cancelado el evento (S/N)?")).lower()
        if nuevo_cancelado == "s":
            eventos[indice]['cancelado'] = True
            break
        elif nuevo_cancelado == "n":
            eventos[indice]['cancelado'] = False
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese 'S' o 'N'.")

    nueva_asistencia = input("\nSi el evento ya aconteció, no se olvide de ingresar la cantidad de personas que asistieron: ")
    if nueva_asistencia:
        eventos[indice]["asistencia"] = int(nueva_asistencia)

    guardar_datos(eventos)
    print("\nEvento actualizado:")
    mostrar_data_en_tabla([eventos[indice]])
    print("\nEvento actualizado exitosamente!")
    input("Presione la tecla ENTER para continuar.")

def eliminar_evento():
    """
    La función carga el listado de eventos, lo muestra por consola y pregunta al usuario el id del evento que desea eliminar.
    A partir del ID, obtiene el índice del evento a través de la función buscar_indice_por_id() y muestra el evento a eliminar por consola.
    Se muestra el evento a eliminar por consola y se solicita confirmación por parte del usuario.
    Si responde afirmativamente, se elimina el evento, se actualiza el diccionario y se guarda los datos a través de guardar_datos().
    """
    eventos = cargar_datos()

    if not eventos:
        print("\nNo hay eventos para eliminar.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    ver_eventos_total()

    id_evento = int(input("\nIngrese el número de ID del evento a eliminar: "))
    indice = buscar_indice_por_id(id_evento)

    if indice is None:
        print("\nError: No existe un evento con ese ID.")
        input("Presione la tecla ENTER para continuar.")
        return

    mostrar_data_en_tabla([eventos[indice]])

    while True:
        confirmacion = input("\n¿Está seguro que desea eliminar el siguiente evento? (S/N): ").lower()
        if confirmacion == "s":
            eventos.pop(indice)
            guardar_datos(eventos)
            print("\nEvento eliminado exitosamente!")
            break
        elif confirmacion == "n":
            print("\nEvento no eliminado.")
            break
        else:
            print("\nOpción no válida.")
            print("Por favor, ingrese 'S' o 'N'.")

    input("Presione la tecla ENTER para continuar.")
    return
