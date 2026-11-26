from datetime import datetime

CAMPOS = ["dni", "nombre", "codigo", "asunto", "fecha"]


def validar_dni(dni):
    if len(dni) != 8 or not dni.isdigit():
        return False, "El DNI debe tener exactamente 8 dígitos numéricos."
    return True, ""


def validar_nombre(nombre):
    if nombre == "":
        return False, "El nombre del ciudadano es obligatorio."
    if not nombre.replace(" ", "").isalpha():
        return False, "El nombre solo puede contener letras y espacios."
    return True, ""


def validar_codigo(codigo):
    if not codigo.startswith("EXP-"):
        return False, "El código debe empezar con 'EXP-' (ej. EXP-001)."
    numero = codigo[4:]
    if len(numero) < 3 or not numero.isdigit():
        return False, "Después de 'EXP-' deben ir al menos 3 dígitos."
    return True, ""


def validar_asunto(asunto):
    if len(asunto) < 5:
        return False, "El asunto es obligatorio (mínimo 5 caracteres)."
    if "|" in asunto:
        return False, "El asunto no puede contener el carácter '|'."
    return True, ""


def validar_fecha(fecha):
    try:
        datetime.strptime(fecha, "%d/%m/%Y")
    except ValueError:
        return False, "La fecha debe ser real y tener formato DD/MM/AAAA."
    return True, ""


VALIDADORES = {
    "dni": validar_dni,
    "nombre": validar_nombre,
    "codigo": validar_codigo,
    "asunto": validar_asunto,
    "fecha": validar_fecha,
}


def validar_expediente(exp):
    errores = []
    for campo in CAMPOS:
        ok, msg = VALIDADORES[campo](exp.get(campo, ""))
        if not ok:
            errores.append(msg)
    return errores
