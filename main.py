def cargar_estudiantes(ruta):
    """Lee estudiantes.txt y devuelve un diccionario {codigo: nombre}."""
    estudiantes = {}

    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            partes = linea.strip().split(",")
            codigo = partes[0]
            nombre = partes[1]
            estudiantes[codigo] = nombre

    return estudiantes


def cargar_notas(ruta):
    """Lee notas.txt y devuelve un diccionario {codigo: nota}."""
    notas = {}

    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            partes = linea.strip().split(",")
            codigo = partes[0]
            nota = int(partes[1])
            notas[codigo] = nota

    return notas


def cargar_asistencia(ruta):
    """Lee asistencia.txt y devuelve un diccionario {codigo: porcentaje}."""
    asistencia = {}

    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            partes = linea.strip().split(",")
            codigo = partes[0]
            porcentaje = int(partes[1])
            asistencia[codigo] = porcentaje

    return asistencia


def main():
    print("=== SISTEMA DE ANÁLISIS DE ESTUDIANTES ===")

    try:
        estudiantes = cargar_estudiantes("datos/estudiantes.txt")
        notas = cargar_notas("datos/notas.txt")
        asistencia = cargar_asistencia("datos/asistencia.txt")

        # TODO: Unir la información de los tres archivos.
        # TODO: Mostrar nombre, nota, asistencia y estado.
        # TODO: Calcular promedio de notas.
        # TODO: Calcular promedio de asistencia.
        # TODO: Encontrar mejor y peor nota.
        # TODO: Contar aprobados y reprobados.
        # TODO: Crear reporte.txt como reto adicional.

        print("\nArchivos cargados correctamente.")
        print(f"Estudiantes encontrados: {len(estudiantes)}")

    except FileNotFoundError as error:
        print(f"ERROR: No se encontró uno de los archivos: {error.filename}")

    except ValueError:
        print("ERROR: Uno de los archivos contiene un dato numérico inválido.")


if __name__ == "__main__":
    main()
