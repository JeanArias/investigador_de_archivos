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

        # Unir la información de los tres archivos usando el código como llave.
        print("\n===== REPORTE DE ESTUDIANTES =====")

        aprobados = 0
        reprobados = 0
        suma_notas = 0
        suma_asistencia = 0
        mejor_codigo = None
        peor_codigo = None
        lineas_reporte = ["===== REPORTE FINAL ====="]

        for codigo, nombre in estudiantes.items():
            nota = notas[codigo]
            porcentaje = asistencia[codigo]

            # Clasificar cada estudiante.
            if nota >= 70 and porcentaje >= 80:
                estado = "APROBADO"
                aprobados += 1
            else:
                estado = "REPROBADO"
                reprobados += 1

            suma_notas += nota
            suma_asistencia += porcentaje

            if mejor_codigo is None or nota > notas[mejor_codigo]:
                mejor_codigo = codigo
            if peor_codigo is None or nota < notas[peor_codigo]:
                peor_codigo = codigo

            # Mostrar la información de cada estudiante.
            print(f"Código: {codigo}")
            print(f"Nombre: {nombre}")
            print(f"Nota: {nota}")
            print(f"Asistencia: {porcentaje}%")
            print(f"Estado: {estado}")
            print()

            lineas_reporte.append(f"{nombre} - {nota} - {porcentaje}% - {estado}")

        # Estadísticas generales.
        promedio_notas = suma_notas / len(estudiantes)
        promedio_asistencia = suma_asistencia / len(estudiantes)

        print("===== ESTADÍSTICAS =====")
        print(f"Promedio de notas: {promedio_notas}")
        print(f"Promedio de asistencia: {round(promedio_asistencia)}%")
        print(f"Mejor nota: {estudiantes[mejor_codigo]} - {notas[mejor_codigo]}")
        print(f"Menor nota: {estudiantes[peor_codigo]} - {notas[peor_codigo]}")
        print(f"Aprobados: {aprobados}")
        print(f"Reprobados: {reprobados}")

        # Reto adicional: guardar el reporte en reporte.txt.
        lineas_reporte.append("")
        lineas_reporte.append(f"Promedio de notas: {promedio_notas}")
        lineas_reporte.append(f"Promedio de asistencia: {round(promedio_asistencia)}%")
        lineas_reporte.append(f"Aprobados: {aprobados}")
        lineas_reporte.append(f"Reprobados: {reprobados}")

        with open("reporte.txt", "w", encoding="utf-8") as reporte:
            for linea in lineas_reporte:
                reporte.write(linea + "\n")

        print("\nArchivos cargados correctamente.")
        print(f"Estudiantes encontrados: {len(estudiantes)}")
        print("El reporte fue guardado en reporte.txt")

    except FileNotFoundError as error:
        mensajes = {
            "datos/estudiantes.txt": "ERROR: No se pudo encontrar el archivo de estudiantes.",
            "datos/notas.txt": "ERROR: No se pudo encontrar el archivo de notas.",
            "datos/asistencia.txt": "ERROR: No se pudo encontrar el archivo de asistencia.",
        }
        print(mensajes.get(error.filename, f"ERROR: No se encontró el archivo: {error.filename}"))

    except ValueError:
        print("ERROR: Uno de los archivos contiene un dato numérico inválido.")


if __name__ == "__main__":
    main()
