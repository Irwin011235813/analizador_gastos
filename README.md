# Analizador de Gastos CSV en Python

Proyecto de nivel **Junior** enfocado en el procesamiento de datos estructurados, manejo de archivos y la creación de reportes financieros simples desde la terminal.

##  Funcionalidades
- **Lectura de Archivos:** Procesa datos desde cualquier archivo `.csv` compatible.
- **Análisis de Datos:** Calcula el gasto total general.
- **Agrupación:** Sumariza los gastos por cada categoría única presente en el CSV.
- **Manejo de Errores:** Incluye validaciones para archivos no encontrados o datos numéricos incorrectos.
- **Flexibilidad:** Acepta el nombre del archivo como argumento de línea de comandos.

##  Tecnologías utilizadas
- **Python 3.12+**
- **Módulo `csv`:** Para la lectura nativa de archivos.
- **Módulo `sys`:** Para recibir argumentos desde la terminal.
- **Estructuras de Datos:** Uso eficiente de diccionarios para la agregación de totales.

##  Cómo ejecutarlo
Para correr este analizador, necesitas Python instalado.

1. Asegúrate de tener un archivo CSV con las columnas `fecha, categoria, monto, descripcion`.
2. Abre la terminal en la carpeta del proyecto.
3. Ejecuta el siguiente comando, reemplazando `gastos.csv` por el nombre de tu archivo:
   ```bash
   python analizador.py gastos.csv
