def clave_fecha(exp):
    dia, mes, anio = exp["fecha"].split("/")
    return anio + mes + dia


def clave_codigo(exp):
    return exp["codigo"]


def clave_dni(exp):
    return exp["dni"]


CRITERIOS = {"codigo": clave_codigo, "fecha": clave_fecha, "dni": clave_dni}


def ordenar_expedientes(expedientes, criterio="codigo"):
    clave = CRITERIOS[criterio]
    copia = list(expedientes)
    for i in range(1, len(copia)):
        actual = copia[i]
        j = i - 1
        while j >= 0 and clave(copia[j]) > clave(actual):
            copia[j + 1] = copia[j]
            j -= 1
        copia[j + 1] = actual
    return copia
