import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from joblib import dump


def cargar_datos(ruta_archivo):
    """
    Carga el archivo Excel y retorna un DataFrame.
    """
    return pd.read_excel(ruta_archivo)


def crear_variables_derivadas(df):
    """
    Crea variables útiles para el análisis.
    """
    df = df.copy()

    df["eficiencia_tratamiento_pct"] = np.where(
        df["DBO_entrada_mg_L"] > 0,
        ((df["DBO_entrada_mg_L"] - df["DBO_salida_mg_L"]) / df["DBO_entrada_mg_L"]) * 100,
        np.nan
    )

    df["alerta_operativa"] = np.where(
        (df["cumplimiento_norma"] == 0) | (df["eficiencia_tratamiento_pct"] < 80),
        "Alerta",
        "Normal"
    )

    return df


def resumen_por_planta(df):
    """
    Genera un resumen promedio por planta.
    """
    resumen = df.groupby("planta").agg({
        "caudal_entrada_m3_d": "mean",
        "DBO_entrada_mg_L": "mean",
        "DBO_salida_mg_L": "mean",
        "energia_aeracion_kWh": "mean",
        "lodos_generados_kg_d": "mean",
        "eficiencia_tratamiento_pct": "mean",
        "cumplimiento_norma": "mean"
    }).round(2)

    resumen = resumen.rename(columns={
        "caudal_entrada_m3_d": "caudal_promedio_m3_d",
        "DBO_entrada_mg_L": "DBO_entrada_promedio_mg_L",
        "DBO_salida_mg_L": "DBO_salida_promedio_mg_L",
        "energia_aeracion_kWh": "energia_promedio_kWh",
        "lodos_generados_kg_d": "lodos_promedio_kg_d",
        "eficiencia_tratamiento_pct": "eficiencia_promedio_pct",
        "cumplimiento_norma": "cumplimiento_promedio"
    })

    resumen["cumplimiento_promedio"] = (resumen["cumplimiento_promedio"] * 100).round(2)

    return resumen


def exportar_reportes(df):
    """
    Exporta archivos Excel para dos áreas:
    Operaciones y Gestión Ambiental.
    """
    reporte_operaciones = df[[
        "fecha_registro",
        "planta",
        "caudal_entrada_m3_d",
        "DBO_entrada_mg_L",
        "DBO_salida_mg_L",
        "energia_aeracion_kWh",
        "lodos_generados_kg_d",
        "eficiencia_tratamiento_pct",
        "alerta_operativa"
    ]].copy()

    reporte_gestion_ambiental = df[[
        "fecha_registro",
        "planta",
        "DBO_salida_mg_L",
        "cumplimiento_norma"
    ]].copy()

    reporte_gestion_ambiental["cumplimiento_norma"] = reporte_gestion_ambiental[
        "cumplimiento_norma"
    ].map({1: "Cumple", 0: "No cumple"})

    reporte_operaciones.to_excel("reporte_operaciones.xlsx", index=False)
    reporte_gestion_ambiental.to_excel("reporte_gestion_ambiental.xlsx", index=False)

    return reporte_operaciones, reporte_gestion_ambiental


def contar_outliers_iqr(serie):
    """
    Cuenta outliers usando el criterio del IQR.
    """
    q1 = serie.quantile(0.25)
    q3 = serie.quantile(0.75)
    iqr = q3 - q1
    li = q1 - 1.5 * iqr
    ls = q3 + 1.5 * iqr
    return int(((serie < li) | (serie > ls)).sum())


def evaluar_calidad_datos(df):
    """
    Evalúa calidad del dataset:
    - nulos
    - duplicados
    - repeticiones por fecha y planta
    - outliers
    - indicadores básicos
    """
    df = df.copy()

    n_registros = len(df)
    n_columnas = len(df.columns)
    nulos = df.isnull().sum().sum()
    duplicados_completos = df.duplicated().sum()

    duplicados_fecha_planta = df.duplicated(subset=["fecha_registro", "planta"]).sum()

    outliers_caudal = contar_outliers_iqr(df["caudal_entrada_m3_d"])
    outliers_energia = contar_outliers_iqr(df["energia_aeracion_kWh"])
    outliers_lodos = contar_outliers_iqr(df["lodos_generados_kg_d"])
    outliers_dbo_salida = contar_outliers_iqr(df["DBO_salida_mg_L"])

    eficiencia_media = np.mean(df["eficiencia_tratamiento_pct"])
    eficiencia_std = np.std(df["eficiencia_tratamiento_pct"], ddof=1)

    ic_eficiencia = stats.t.interval(
        0.95,
        df=len(df["eficiencia_tratamiento_pct"]) - 1,
        loc=eficiencia_media,
        scale=stats.sem(df["eficiencia_tratamiento_pct"], nan_policy="omit")
    )

    cumplimiento_general = float(np.mean(df["cumplimiento_norma"]) * 100)

    reporte = {
        "n_registros": int(n_registros),
        "n_columnas": int(n_columnas),
        "nulos_totales": int(nulos),
        "duplicados_completos": int(duplicados_completos),
        "duplicados_fecha_planta": int(duplicados_fecha_planta),
        "outliers_caudal": int(outliers_caudal),
        "outliers_energia": int(outliers_energia),
        "outliers_lodos": int(outliers_lodos),
        "outliers_DBO_salida": int(outliers_dbo_salida),
        "eficiencia_media_pct": float(round(eficiencia_media, 2)),
        "eficiencia_std_pct": float(round(eficiencia_std, 2)),
        "ic95_eficiencia_pct": (
            float(round(ic_eficiencia[0], 2)),
            float(round(ic_eficiencia[1], 2))
        ),
        "cumplimiento_general_pct": float(round(cumplimiento_general, 2))
    }

    return reporte


def guardar_reporte_calidad(reporte):
    """
    Guarda el reporte de calidad en formato joblib.
    """
    dump(reporte, "reporte_calidad.joblib")


def graficar_dashboard(df, resumen):
    """
    Genera dashboard exploratorio y lo guarda como imagen.
    """
    plt.figure(figsize=(14, 10))

    # Gráfico 1
    plt.subplot(2, 2, 1)
    sns.barplot(
        x=resumen.index,
        y=resumen["cumplimiento_promedio"],
        hue=resumen.index,
        legend=False
    )
    plt.title("Cumplimiento normativo promedio por planta")
    plt.ylabel("Cumplimiento (%)")
    plt.xlabel("Planta")

    # Gráfico 2
    plt.subplot(2, 2, 2)
    sns.barplot(
        x=resumen.index,
        y=resumen["eficiencia_promedio_pct"],
        hue=resumen.index,
        legend=False
    )
    plt.title("Eficiencia promedio del tratamiento por planta")
    plt.ylabel("Eficiencia (%)")
    plt.xlabel("Planta")

    # Gráfico 3
    plt.subplot(2, 2, 3)
    sns.boxplot(data=df, x="planta", y="DBO_salida_mg_L", hue="planta", legend=False)
    plt.title("Distribución de DBO de salida por planta")
    plt.ylabel("DBO salida (mg/L)")
    plt.xlabel("Planta")

    # Gráfico 4
    plt.subplot(2, 2, 4)
    sns.scatterplot(
        data=df,
        x="caudal_entrada_m3_d",
        y="DBO_salida_mg_L",
        hue="planta"
    )
    plt.title("Caudal de entrada vs DBO de salida")
    plt.xlabel("Caudal entrada (m3/d)")
    plt.ylabel("DBO salida (mg/L)")

    plt.tight_layout()
    plt.savefig("dashboard_aqualimpia.png", dpi=300, bbox_inches="tight")
    plt.show()
    