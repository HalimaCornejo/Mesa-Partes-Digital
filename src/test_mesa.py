import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from almacenamiento import cargar_expedientes, guardar_expediente
from busqueda import buscar_por_codigo, buscar_por_dni, busqueda_binaria_codigo
from ordenamiento import ordenar_expedientes
from validaciones import (validar_asunto, validar_codigo, validar_dni,
                          validar_expediente, validar_fecha, validar_nombre)


def exp(codigo, dni="70529347", fecha="15/10/2025", asunto="Renovación de DNI", nombre="Ana Torres"):
    return {"dni": dni, "nombre": nombre, "codigo": codigo, "asunto": asunto, "fecha": fecha}


class TestValidaciones(unittest.TestCase):
    def test_dni(self):
        self.assertTrue(validar_dni("70529347")[0])
        for malo in ["", "1234567", "123456789", "7052934A", "7052 347"]:
            self.assertFalse(validar_dni(malo)[0], malo)

    def test_nombre(self):
        self.assertTrue(validar_nombre("María Ñañez")[0])
        self.assertFalse(validar_nombre("")[0])
        self.assertFalse(validar_nombre("Ana123")[0])

    def test_codigo(self):
        self.assertTrue(validar_codigo("EXP-001")[0])
        for malo in ["", "001", "EXP-1", "EXP-ABC", "exp-001"]:
            self.assertFalse(validar_codigo(malo)[0], malo)

    def test_asunto(self):
        self.assertTrue(validar_asunto("Licencia de funcionamiento")[0])
        self.assertFalse(validar_asunto("abc")[0])
        self.assertFalse(validar_asunto("Queja | urgente")[0])

    def test_fecha(self):
        self.assertTrue(validar_fecha("29/02/2024")[0])      # bisiesto
        for malo in ["", "29/02/2025", "31/04/2025", "2025-10-15", "15/13/2025"]:
            self.assertFalse(validar_fecha(malo)[0], malo)

    def test_expediente_completo(self):
        self.assertEqual(validar_expediente(exp("EXP-001")), [])
        self.assertEqual(len(validar_expediente({})), 5)


class TestPersistencia(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.ruta = os.path.join(self.dir.name, "e.txt")

    def tearDown(self):
        self.dir.cleanup()

    def test_archivo_inexistente(self):
        self.assertEqual(cargar_expedientes(self.ruta), ([], 0))

    def test_guardar_y_recargar(self):
        guardar_expediente(exp("EXP-001"), self.ruta)
        guardar_expediente(exp("EXP-002", dni="45871236"), self.ruta)
        datos, omitidas = cargar_expedientes(self.ruta)   # simula reiniciar el programa
        self.assertEqual(len(datos), 2)
        self.assertEqual(omitidas, 0)
        self.assertEqual(datos[1]["dni"], "45871236")

    def test_linea_danada(self):
        guardar_expediente(exp("EXP-001"), self.ruta)
        with open(self.ruta, "a", encoding="utf-8") as f:
            f.write("linea rota sin separadores\n")
        datos, omitidas = cargar_expedientes(self.ruta)
        self.assertEqual((len(datos), omitidas), (1, 1))


class TestBusquedaYOrden(unittest.TestCase):
    def setUp(self):
        self.datos = [exp("EXP-003", fecha="02/11/2025"),
                      exp("EXP-001", dni="45871236", fecha="20/10/2025"),
                      exp("EXP-002", fecha="15/12/2024")]

    def test_buscar_codigo(self):
        self.assertEqual(buscar_por_codigo(self.datos, " exp-001 ")["dni"], "45871236")
        self.assertIsNone(buscar_por_codigo(self.datos, "EXP-999"))
        self.assertIsNone(buscar_por_codigo([], "EXP-001"))

    def test_buscar_dni(self):
        self.assertEqual(len(buscar_por_dni(self.datos, "70529347")), 2)
        self.assertEqual(buscar_por_dni(self.datos, "00000000"), [])

    def test_ordenar_codigo(self):
        r = ordenar_expedientes(self.datos, "codigo")
        self.assertEqual([e["codigo"] for e in r], ["EXP-001", "EXP-002", "EXP-003"])
        self.assertEqual(self.datos[0]["codigo"], "EXP-003")   # original intacto

    def test_ordenar_fecha_cruza_anios(self):
        r = ordenar_expedientes(self.datos, "fecha")
        self.assertEqual([e["codigo"] for e in r], ["EXP-002", "EXP-001", "EXP-003"])

    def test_ordenar_vacia_y_un_elemento(self):
        self.assertEqual(ordenar_expedientes([], "codigo"), [])
        self.assertEqual(len(ordenar_expedientes(self.datos[:1], "dni")), 1)

    def test_binaria(self):
        r = ordenar_expedientes(self.datos, "codigo")
        self.assertEqual(busqueda_binaria_codigo(r, "EXP-002"), 1)
        self.assertEqual(busqueda_binaria_codigo(r, "EXP-999"), -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
