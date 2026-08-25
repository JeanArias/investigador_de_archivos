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

        registros = []
        for codigo, nombre in estudiantes.items():
            nota = notas[codigo]
            porcentaje_asistencia = asistencia[codigo]
            estado = "Aprobado" if nota >= 70 and porcentaje_asistencia >= 80 else "Reprobado"
            registros.append({
                "codigo": codigo,
                "nombre": nombre,
                "nota": nota,
                "asistencia": porcentaje_asistencia,
                "estado": estado,
            })

        promedio_notas = sum(registro["nota"] for registro in registros) / len(registros)
        promedio_asistencia = sum(
            registro["asistencia"] for registro in registros
        ) / len(registros)
        mejor_nota = max(registros, key=lambda registro: registro["nota"])
        peor_nota = min(registros, key=lambda registro: registro["nota"])
        aprobados = sum(registro["estado"] == "Aprobado" for registro in registros)
        reprobados = len(registros) - aprobados

        lineas_reporte = [
            "=== REPORTE DE ANÁLISIS DE ESTUDIANTES ===",
            "",
            "Detalle de estudiantes:",
        ]
        for registro in registros:
            linea = (
                f"{registro['codigo']} - {registro['nombre']}: "
                f"Nota {registro['nota']}, "
                f"Asistencia {registro['asistencia']}%, "
                f"{registro['estado']}"
            )
            lineas_reporte.append(linea)

        lineas_reporte.extend([
            "",
            f"Promedio de notas: {promedio_notas:.2f}",
            f"Promedio de asistencia: {promedio_asistencia:.2f}%",
            f"Mejor nota: {mejor_nota['nombre']} ({mejor_nota['nota']})",
            f"Peor nota: {peor_nota['nombre']} ({peor_nota['nota']})",
            f"Aprobados: {aprobados}",
            f"Reprobados: {reprobados}",
        ])

        print("\n".join(lineas_reporte))

        with open("reporte.txt", "w", encoding="utf-8") as archivo:
            archivo.write("\n".join(lineas_reporte) + "\n")

        print("\nArchivos cargados correctamente.")
        print(f"Estudiantes encontrados: {len(estudiantes)}")

    except FileNotFoundError as error:
        print(f"ERROR: No se encontró uno de los archivos: {error.filename}")

    except ValueError:
        print("ERROR: Uno de los archivos contiene un dato numérico inválido.")


if __name__ == "__main__":
    main()
# TODO: Unir la información de los tres archivos.
# TODO: Mostrar nombre, nota, asistencia y estado.
# TODO: Calcular promedio de notas.
# TODO: Calcular promedio de asistencia.
# TODO: Encontrar mejor y peor nota.
# TODO: Contar aprobados y reprobados.
# TODO: Crear reporte.txt como reto adicional.
