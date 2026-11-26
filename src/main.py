from almacenamiento import ARCHIVO_DEFECTO, cargar_expedientes, guardar_expediente
from busqueda import buscar_por_codigo, buscar_por_dni
from ordenamiento import CRITERIOS, ordenar_expedientes
from validaciones import validar_expediente


def pedir_datos():
    return {
        "dni": input("DNI del ciudadano (8 dígitos): ").strip(),
        "nombre": input("Nombre completo: ").strip(),
        "codigo": input("Código de expediente (ej. EXP-001): ").strip().upper(),
        "asunto": input("Asunto del trámite: ").strip(),
        "fecha": input("Fecha de ingreso (DD/MM/AAAA): ").strip(),
    }


def mostrar(exp):
    print(f"  {exp['codigo']} | DNI {exp['dni']} | {exp['nombre']} | {exp['fecha']} | {exp['asunto']}")


def registrar(expedientes, ruta):
    print("\n--- REGISTRAR EXPEDIENTE ---")
    exp = pedir_datos()
    errores = validar_expediente(exp)
    if buscar_por_codigo(expedientes, exp["codigo"]) is not None:
        errores.append("Ya existe un expediente con ese código.")
    if errores:
        for e in errores:
            print(f"[ERROR] {e}")
        return
    expedientes.append(exp)
    guardar_expediente(exp, ruta)
    print("¡Expediente registrado y guardado permanentemente!")


def consultar(expedientes):
    print("\n--- CONSULTAR EXPEDIENTE ---")
    print("1. Por código   2. Por DNI")
    modo = input("Opción: ").strip()
    if modo == "1":
        exp = buscar_por_codigo(expedientes, input("Código: "))
        if exp is None:
            print("[AVISO] No se encontró ningún expediente con ese código.")
        else:
            mostrar(exp)
    elif modo == "2":
        lista = buscar_por_dni(expedientes, input("DNI: "))
        if not lista:
            print("[AVISO] El ciudadano no tiene expedientes registrados.")
        for exp in lista:
            mostrar(exp)
    else:
        print("[ERROR] Opción no válida.")


def listar(expedientes):
    print("\n--- LISTADO ORDENADO ---")
    if not expedientes:
        print("[AVISO] Aún no hay expedientes registrados.")
        return
    criterio = input("Ordenar por (codigo/fecha/dni): ").strip().lower()
    if criterio not in CRITERIOS:
        print("[ERROR] Criterio no válido.")
        return
    for exp in ordenar_expedientes(expedientes, criterio):
        mostrar(exp)
    print(f"Total: {len(expedientes)} expediente(s).")


def menu(ruta=ARCHIVO_DEFECTO):
    expedientes, omitidas = cargar_expedientes(ruta)
    print(f"Se cargaron {len(expedientes)} expediente(s) desde '{ruta}'.")
    if omitidas:
        print(f"[AVISO] Se omitieron {omitidas} línea(s) dañada(s).")
    opcion = ""
    while opcion != "4":
        print("\n=== MUNICIPALIDAD - MESA DE PARTES DIGITAL ===")
        print("1. Registrar expediente")
        print("2. Consultar expediente")
        print("3. Listar expedientes ordenados")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar(expedientes, ruta)
        elif opcion == "2":
            consultar(expedientes)
        elif opcion == "3":
            listar(expedientes)
        elif opcion == "4":
            print("Cerrando el sistema. ¡Hasta luego!")
        else:
            print("[ERROR] Opción no válida.")


if __name__ == "__main__":
    menu()
