import os

from validaciones import CAMPOS

ARCHIVO_DEFECTO = "expedientes.txt"
SEPARADOR = "|"
ENCABEZADO = SEPARADOR.join(CAMPOS)


def guardar_expediente(expediente, ruta=ARCHIVO_DEFECTO):
    es_nuevo = not os.path.exists(ruta) or os.path.getsize(ruta) == 0
    with open(ruta, "a", encoding="utf-8") as archivo:
        if es_nuevo:
            archivo.write(ENCABEZADO + "\n")
        linea = SEPARADOR.join(expediente[c] for c in CAMPOS)
        archivo.write(linea + "\n")


def cargar_expedientes(ruta=ARCHIVO_DEFECTO):
    expedientes = []
    omitidas = 0
    if not os.path.exists(ruta):
        return expedientes, omitidas
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea == "" or linea == ENCABEZADO:
                continue
            partes = linea.split(SEPARADOR)
            if len(partes) != len(CAMPOS):
                omitidas += 1
                continue
            expedientes.append(dict(zip(CAMPOS, partes)))
    return expedientes, omitidas
