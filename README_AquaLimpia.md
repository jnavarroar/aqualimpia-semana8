# Proyecto AquaLimpia S. A.

## Objetivo
Analizar el desempeño de las plantas de tratamiento de AquaLimpia S. A. para identificar patrones en el caudal de entrada, la carga contaminante, la eficiencia del tratamiento y el cumplimiento normativo, con el fin de apoyar decisiones operacionales y ambientales.

## Datos utilizados
Dataset en formato Excel con registros de plantas de tratamiento. Incluye:
- fecha de registro
- planta
- caudal de entrada
- DBO de entrada
- SST de entrada
- pH de entrada
- energía de aireación
- lodos generados
- DBO de salida
- cumplimiento normativo

## Metodología
1. Carga del dataset.
2. Creación de variables derivadas, como eficiencia de tratamiento y alerta operativa.
3. Generación de resumen comparativo por planta.
4. Exportación de reportes para Operaciones y Gestión Ambiental.
5. Evaluación de calidad de datos.
6. Construcción de dashboard exploratorio.

## Resultados principales
- Se observan diferencias en el porcentaje de cumplimiento entre plantas.
- La eficiencia del tratamiento presenta variaciones, aunque en general supera niveles aceptables.
- El análisis permite detectar alertas operativas y apoyar decisiones preventivas.
- El dashboard facilita comparar desempeño entre plantas y visualizar patrones relevantes.

## Archivos generados
- `reporte_operaciones.xlsx`
- `reporte_gestion_ambiental.xlsx`
- `reporte_calidad.joblib`
- `dashboard_aqualimpia.png`

## Observaciones éticas
La interpretación de los resultados debe considerar el contexto operativo de cada planta y evitar conclusiones simplistas. Las decisiones derivadas del análisis pueden influir en inversiones, fiscalización interna y evaluación de equipos, por lo que la comunicación debe equilibrar hallazgos, limitaciones y riesgos.

## Reproducibilidad
Para ejecutar el análisis:
```bash
python analisis_principal.py
