[README.md](https://github.com/user-attachments/files/35487274/README.md)
# Mesa de Partes Digital

Prototipo en Python para digitalizar el registro de expedientes de una mesa de partes municipal, en el marco de la Ley N.° 31170.
Curso: Fundamentos de Programación (CIIN1205P).

## Funciones
- Registrar expedientes con validación de datos.
- Consultar por código o por DNI.
- Listar expedientes ordenados por código, fecha o DNI.
- Guardar los datos de forma permanente en `expedientes.txt`.

## Estructura
```
src/
  main.py             menú y flujo principal
  validaciones.py     reglas de DNI, nombre, código, asunto y fecha
  almacenamiento.py   lectura y escritura del archivo de texto
  busqueda.py         búsqueda lineal y binaria
  ordenamiento.py     ordenamiento por inserción
  tests/test_mesa.py  pruebas automáticas
expedientes.txt       datos guardados (separador "|")
```

## Requisitos
Python 3.10 o superior. No necesita instalar librerías.

## Ejecutar
Desde la raíz del repositorio:

    python src/main.py

## Probar
    python -m unittest discover -s src -v

## Formato de datos
| Campo  | Regla                              |
|--------|------------------------------------|
| DNI    | 8 dígitos                          |
| Nombre | solo letras y espacios             |
| Código | `EXP-` y al menos 3 dígitos, único |
| Asunto | mínimo 5 caracteres, sin `\|`       |
| Fecha  | DD/MM/AAAA, fecha real             |

## Autores
Halima Cornejo y equipo.
