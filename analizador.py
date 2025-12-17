import csv
import sys

def analizar_gastos(archivo_nombre):
    totales_por_categoria = {}
    total_general = 0

    try:
        with open(archivo_nombre, mode='r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                categoria = fila['categoria']
                monto = float(fila['monto']) # Racionalización: convertir texto a número
                
                # Sumar al total general
                total_general += monto
                
                # Lógica de agrupación (Diccionarios dentro de diccionarios)
                if categoria in totales_por_categoria:
                    totales_por_categoria[categoria] += monto
                else:
                    totales_por_categoria[categoria] = monto
        
        return totales_por_categoria, total_general

    except FileNotFoundError:
        print("Error: No se encontró el archivo CSV.")
        return {}, 0

# Ejecución mecánica
por_categoria, total = analizar_gastos('gastos.csv')

if __name__ == "__main__":
    # Verificamos si el usuario pasó el nombre del archivo
    if len(sys.argv) < 2:
        print("Uso: python analizador.py <nombre_del_archivo.csv>")
    else:
        nombre_archivo = sys.argv[1] # Tomamos el nombre del archivo de la terminal
        por_categoria, total = analizar_gastos(nombre_archivo)

        if total is not None:
            print(f"\n--- RESUMEN DE GASTOS: {nombre_archivo} ---")
            print(f"Total general: ${total:.2f}")
            print("-" * 30)
            for cat, suma in por_categoria.items():
                print(f"{cat:15}: ${suma:8.2f}")
