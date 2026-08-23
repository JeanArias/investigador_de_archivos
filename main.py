def cargar_estudiantes(ruta):
    """Lee estudiantes.txt y devuelve un diccionario {codigo: nombre}."""
    estudiantes = {}
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            if linea.strip():
                partes = linea.strip().split(",")
                codigo = partes[0].strip()
                nombre = partes[1].strip()
                estudiantes[codigo] = nombre
    return estudiantes


def cargar_notas(ruta):
    """Lee notas.txt y devuelve un diccionario {codigo: nota}."""
    notas = {}
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            if linea.strip():
                partes = linea.strip().split(",")
                codigo = partes[0].strip()
                nota = int(partes[1].strip())
                notas[codigo] = nota
    return notas


def cargar_asistencia(ruta):
    """Lee asistencia.txt y devuelve un diccionario {codigo: porcentaje}."""
    asistencia = {}
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            if linea.strip():
                partes = linea.strip().split(",")
                codigo = partes[0].strip()
                porcentaje = int(partes[1].strip())
                asistencia[codigo] = porcentaje
    return asistencia


def main():
    print("=== SISTEMA DE ANÁLISIS DE ESTUDIANTES ===")

    try:
        estudiantes = cargar_estudiantes("datos/estudiantes.txt")
        notas = cargar_notas("datos/notas.txt")
        asistencia = cargar_asistencia("datos/asistencia.txt")

        print("\nArchivos cargados correctamente.")
        print(f"Estudiantes encontrados: {len(estudiantes)}\n")

        # Variables acumuladoras
        total_notas = 0
        total_asistencia = 0
        cantidad = 0

        aprobados = 0
        reprobados = 0

        nota_mayor = -1
        nombre_mayor = ""

        nota_menor = 101
        nombre_menor = ""

        print("===== REPORTE DE ESTUDIANTES =====")

        # Unir información con validación (.get)
        for codigo, nombre in estudiantes.items():
            nota = notas.get(codigo)
            porcentaje = asistencia.get(codigo)

            if nota is None or porcentaje is None:
                print(f"Advertencia: Datos incompletos para el estudiante {nombre} ({codigo})\n")
                continue

            if nota >= 70 and porcentaje >= 80:
                estado = "APROBADO"
                aprobados += 1
            else:
                estado = "REPROBADO"
                reprobados += 1

            print(f"Código: {codigo}")
            print(f"Nombre: {nombre}")
            print(f"Nota: {nota}")
            print(f"Asistencia: {porcentaje}%")
            print(f"Estado: {estado}\n")

            total_notas += nota
            total_asistencia += porcentaje
            cantidad += 1

            if nota > nota_mayor:
                nota_mayor = nota
                nombre_mayor = nombre

            if nota < nota_menor:
                nota_menor = nota
                nombre_menor = nombre

        # Calcular y mostrar estadísticas
        if cantidad > 0:
            promedio_general = total_notas / cantidad
            promedio_asist = total_asistencia / cantidad

            print("==== RESULTADOS ====")
            print(f"Promedio general: {promedio_general:.1f}")
            print(f"Promedio de asistencia: {promedio_asist:.0f}%")
            print(f"Mejor estudiante: {nombre_mayor} - {nota_mayor}")
            print(f"Peor estudiante: {nombre_menor} - {nota_menor}")
            print(f"Aprobados: {aprobados}")
            print(f"Reprobados: {reprobados}\n")

            # Reto adicional: Escribir reporte.txt
            try:
                with open("reporte.txt", "w", encoding="utf-8") as archivo:
                    archivo.write("===== REPORTE FINAL =====\n")
                    for codigo, nombre in estudiantes.items():
                        nota = notas.get(codigo)
                        porcentaje = asistencia.get(codigo)
                        if nota is not None and porcentaje is not None:
                            est = "APROBADO" if (nota >= 70 and porcentaje >= 80) else "REPROBADO"
                            archivo.write(f"{nombre} - {nota} - {porcentaje}% - {est}\n")

                    archivo.write(f"\nPromedio de notas: {promedio_general:.1f}\n")
                    archivo.write(f"Promedio de asistencia: {promedio_asist:.0f}%\n")
                    archivo.write(f"Aprobados: {aprobados}\n")
                    archivo.write(f"Reprobados: {reprobados}\n")
                print("Reporte generado exitosamente en 'reporte.txt'.")
            except IOError:
                print("Error al escribir el archivo de reporte.")
        else:
            print("No se procesaron estudiantes válidos debido a falta de datos.")

    except FileNotFoundError as error:
        print(f"ERROR: No se encontró uno de los archivos: {error.filename}")

    except ValueError:
        print("ERROR: Uno de los archivos contiene un dato numérico inválido.")


if __name__ == "__main__":
    main()