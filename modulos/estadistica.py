"""
Módulo que contiene las funciones destinadas a ofrecer estadística al usuario respecto de los eventos pasados.
"""

from modulos.complementarias import cargar_datos_sin_cancelados, mostrar_data_en_tabla
from tabulate import tabulate

def mostrar_evento_mayor_asistencia():
    eventos = cargar_datos_sin_cancelados()

    if not eventos:
        print("\nNo hay eventos registrados.")
        input("Presione la tecla ENTER para continuar.")
        return

    eventos_con_asistencia= []
    for evento in eventos:
        if evento['asistencia'] is not None:
            eventos_con_asistencia.append(evento)

    mayor_asistencia = eventos_con_asistencia[0]

    for evento in eventos_con_asistencia:
        if evento['asistencia'] > mayor_asistencia['asistencia']:
            mayor_asistencia = evento
    
    print("\nEVENTO CON MAYOR ASISTENCIA:")
    mostrar_data_en_tabla([mayor_asistencia])
    input("Presione la tecla ENTER para continuar.")

def mostrar_asistencia_por_tipo():
    eventos = cargar_datos_sin_cancelados()

    if not eventos:
        print("\nNo hay eventos registrados.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    capacidades = {'A': 200, 'B': 100, 'C': 50}
    estadisticas = {}

    for evento in eventos:
        if evento['asistencia'] is None:
            continue
        
        tipo = evento['tipo']
        salon = evento['salon']
        asistencia = evento['asistencia']
        capacidad = capacidades.get(salon, 0)
        
        if tipo not in estadisticas:
            estadisticas[tipo] = {
                'suma_asistencias': 0,
                'total_eventos': 0,
                'suma_capacidades': 0
            }
        
        estadisticas[tipo]['suma_asistencias'] += asistencia
        estadisticas[tipo]['total_eventos'] += 1
        estadisticas[tipo]['suma_capacidades'] += capacidad
    
    tabla = []
    for tipo, datos in estadisticas.items():
        suma_asist = datos['suma_asistencias']
        total_eventos = datos['total_eventos']
        suma_capacidades = datos['suma_capacidades']
        
        promedio_asist = suma_asist / total_eventos if total_eventos > 0 else 0
        porcentaje_ocupacion = (suma_asist / suma_capacidades) * 100 if suma_capacidades > 0 else 0
        
        tabla.append([
            tipo.capitalize(),
            suma_asist,
            f"{promedio_asist:.1f}",
            f"{porcentaje_ocupacion:.1f}"
        ])

    headers = [
        "Tipo de Evento", 
        "Asistencia Total", 
        "Promedio de Asistencia", 
        "% Ocupación (vs capacidad)"
    ]
    
    print("\nESTADÍSTICAS DE ASISTENCIA POR TIPO DE EVENTO:")
    print("Capacidades de los salones:  A --> 200 personas, B --> 100 personas, C --> 50 personas")
    print(tabulate(tabla, headers=headers, tablefmt="rounded_grid", numalign="center"))
    input("Presione la tecla ENTER para continuar.")
    print("")
    print("")

def mostrar_asistencia_por_salon():
    eventos = cargar_datos_sin_cancelados()

    if not eventos:
        print("\nNo hay eventos registrados.")
        input("Presione la tecla ENTER para continuar.")
        return
    
    capacidades = {'A': 200, 'B': 100, 'C': 50}
    estadisticas = {}
    
    for evento in eventos:
        if evento['asistencia'] is None:
            continue
        
        salon = evento['salon']
        asistencia = evento['asistencia']
        capacidad = capacidades.get(salon, 0)
        
        if salon not in estadisticas:
            estadisticas[salon] = {
                'suma_asistencias': 0,
                'total_eventos': 0,
                'suma_capacidades': 0
            }
        
        estadisticas[salon]['suma_asistencias'] += asistencia
        estadisticas[salon]['total_eventos'] += 1
        estadisticas[salon]['suma_capacidades'] += capacidad
    
    tabla = []
    for salon, datos in estadisticas.items():
        suma_asist = datos['suma_asistencias']
        total_eventos = datos['total_eventos']
        suma_capacidades = datos['suma_capacidades']
        
        promedio_asist = suma_asist / total_eventos if total_eventos > 0 else 0
        porcentaje_ocupacion = (suma_asist / suma_capacidades) * 100 if suma_capacidades > 0 else 0
        
        tabla.append([
            salon.capitalize(),
            suma_asist,
            f"{promedio_asist:.1f}",
            f"{porcentaje_ocupacion:.1f}"
        ])

    headers = [
        "Salón", 
        "Asistencia Total", 
        "Promedio de Asistencia", 
        "% Ocupación (vs capacidad)"
    ]
    
    print("\nESTADÍSTICAS DE ASISTENCIA POR SALÓN:")
    print("Capacidades de los salones:  A --> 200 personas, B --> 100 personas, C --> 50 personas")
    print(tabulate(tabla, headers=headers, tablefmt="rounded_grid", numalign="center", stralign="center"))
    input("Presione la tecla ENTER para continuar.")
    print("")
    print("")