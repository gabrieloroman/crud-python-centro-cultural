"""
Módulo que contiene las funciones destinadas al soporte de las funciones de otros módulos.
"""

import os
import json
from tabulate import tabulate
from fpdf import FPDF

carpeta_json = "datos"
nombre_archivo_json = "eventos.json"

def cargar_datos():
    """Carga la totalidad de los datos. Devuelve type(dict)"""
    ruta = os.path.join('.', carpeta_json, nombre_archivo_json) 

    if os.path.exists(ruta):
        with open(ruta, 'r', encoding="utf-8") as archivo_json:
            eventos = json.load(archivo_json)
            eventos = sorted(eventos, key=obtener_fecha)
            return eventos
    else:
        print('El archivo deseado no se encuentra disponible. Fijate de estar parado en la carpeta correcta de tu terminal.')
        input("Presione la tecla ENTER para continuar.")

def obtener_fecha(evento):
    """Busca las fechas individuales de los eventos. Devuelve type(str)"""
    return evento['fecha']

def cargar_datos_sin_cancelados():
    """Carga la totalidad de los datos, exceptuando los eventos cancelados. Devuelve type(dict)"""
    eventos = cargar_datos()
    eventos_sin_cancelados = []

    for evento in eventos:
        if evento['cancelado'] is not True:
            eventos_sin_cancelados.append(evento)
    return eventos_sin_cancelados

def guardar_datos(eventos):
    """Guarda los eventos en un archivo JSON. No devuelve nada."""
    ruta = os.path.join('.', carpeta_json, nombre_archivo_json)
    with open(ruta, 'w', encoding="utf-8") as archivo_json:
        json.dump(eventos, archivo_json, indent=4)

def buscar_indice_por_id(id_evento_buscado):
    """Busca el índice de un evento a partir de su número de ID. Devuelve type(int)"""
    eventos = cargar_datos()
    for indice in range(len(eventos)):
        if eventos[indice]['id'] == id_evento_buscado:
            return indice
    return None

def obtener_proximo_id(eventos):
    """Compara los números de ID de los eventos y devuelve el número más alto + 1. Devuelve type(int)"""
    if not eventos:
        return 1
    
    id_maximo = eventos[0]['id']
    for evento in eventos:
        id_iterable = evento['id']
        if id_iterable > id_maximo:
            id_maximo = id_iterable
    return id_maximo + 1

def mostrar_data_en_tabla(data):
    """Presenta la información por consola en formato de tabla. No devuelve datos."""
    if len(data) > 0:
        print(tabulate(data, headers="keys", tablefmt="rounded_grid", maxcolwidths=[None, 24, 24]))
    else:
        print("La consulta realizada no registra ningún evento.")

def generar_pdf_eventos(eventos, titulo, nombre_archivo_base="eventos.pdf"):
    """Exporta los eventos consultados a unarchivo de formato PDF."""
    nombre_archivo = nombre_archivo_base
    contador = 1
    nombre_sin_ext, extension = os.path.splitext(nombre_archivo_base)

    while os.path.exists(os.path.join('.', "exportados", nombre_archivo)):
        nombre_archivo = f"{nombre_sin_ext}{contador:02d}{extension}"
        contador += 1

    pdf = FPDF(orientation="landscape")
    pdf.add_page()
    pdf.set_page_label(label_style="D", label_start=1)

    pdf.set_font("helvetica", "B", 16)
    pdf.cell(0, 10, titulo, 0, 1, "C")
    pdf.ln(2)

    pdf.set_font("helvetica", "", 10)

    pdf.set_fill_color(200, 220, 255)
    pdf.set_font("helvetica", "B", 10)
    pdf.cell(20, 8, "ID", 1, 0, "C", 1)
    pdf.cell(80, 8, "Nombre", 1, 0, "L", 1)
    pdf.cell(80, 8, "Artista", 1, 0, "L", 1)
    pdf.cell(25, 8, "Tipo", 1, 0, "C", 1)
    pdf.cell(15, 8, "Salón", 1, 0, "C", 1)
    pdf.cell(25, 8, "Fecha", 1, 0, "C", 1)
    pdf.cell(25, 8, "Asistencia", 1, 1, "C", 1)
    pdf.set_font("helvetica", "", 10)

    for evento in eventos:
        if evento['cancelado']:
            pdf.set_text_color(200, 50, 50)
            pdf.set_font("helvetica", "I", 10)
        else:
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("helvetica", "", 10)

        pdf.cell(20, 7, str(evento['id']), 1, 0, "C")
        pdf.cell(80, 7, evento['nombre'], 1, 0, "L")
        pdf.cell(80, 7, evento['artista'], 1, 0, "L")
        pdf.cell(25, 7, evento['tipo'], 1, 0, "C")
        pdf.cell(15, 7, evento['salon'], 1, 0, "C")
        pdf.cell(25, 7, evento['fecha'], 1, 0, "C")
        pdf.cell(25, 7, str(evento['asistencia']), 1, 1, "C")

    pdf.output(os.path.join('.', "exportados", nombre_archivo))
    print(f"PDF '{nombre_archivo}' generado exitosamente.")