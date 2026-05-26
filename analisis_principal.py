from funciones_agua import (
    cargar_datos,
    crear_variables_derivadas,
    resumen_por_planta,
    exportar_reportes,
    evaluar_calidad_datos,
    guardar_reporte_calidad,
    graficar_dashboard
)


def main():
    # 1. Cargar datos
    ruta = "dataset_set_A_aguas_residuales.xlsx"
    df = cargar_datos(ruta)

    # 2. Crear variables derivadas
    df = crear_variables_derivadas(df)

    # 3. Mostrar primeras filas
    print("\nPRIMERAS FILAS DEL DATASET")
    print(df.head())

    # 4. Información general
    print("\nINFORMACIÓN GENERAL")
    print(df.info())

    # 5. Resumen por planta
    resumen = resumen_por_planta(df)
    print("\nRESUMEN POR PLANTA")
    print(resumen)

    # 6. Exportar reportes
    exportar_reportes(df)
    print("\nSe generaron los archivos:")
    print("- reporte_operaciones.xlsx")
    print("- reporte_gestion_ambiental.xlsx")

    # 7. Evaluación de calidad de datos
    reporte_calidad = evaluar_calidad_datos(df)
    guardar_reporte_calidad(reporte_calidad)

    print("\nREPORTE DE CALIDAD DE DATOS")
    for clave, valor in reporte_calidad.items():
        print(f"{clave}: {valor}")

    # 8. Dashboard
    graficar_dashboard(df, resumen)
    print("\nSe generó el archivo dashboard_aqualimpia.png")

    print("\nProceso finalizado correctamente.")


if __name__ == "__main__":
    main()
