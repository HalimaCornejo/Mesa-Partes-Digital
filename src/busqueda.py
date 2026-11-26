def buscar_por_codigo(expedientes, codigo):
    codigo = codigo.strip().upper()
    for exp in expedientes:
        if exp["codigo"] == codigo:
            return exp
    return None


def buscar_por_dni(expedientes, dni):
    encontrados = []
    for exp in expedientes:
        if exp["dni"] == dni.strip():
            encontrados.append(exp)
    return encontrados


def busqueda_binaria_codigo(ordenados_por_codigo, codigo):
    inicio, fin = 0, len(ordenados_por_codigo) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        actual = ordenados_por_codigo[medio]["codigo"]
        if actual == codigo:
            return medio
        if actual < codigo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1
