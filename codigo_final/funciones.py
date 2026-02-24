import csv

def cargar_csv(ruta_csv):
    """
    Carga el archivo CSV y lo transforma en una matriz de 10x20.
    
    Parametro: Ruta del archivo CSV.
    Retorna: Matriz de 10x20 con los datos del archivo.
    """
    datos_csv = []
    try:
        with open(ruta_csv, mode="r", encoding="utf-8") as archivo_csv:
            lector_csv = csv.reader(archivo_csv)
            for linea in lector_csv:
                datos_csv.append(linea)
        
        if len(datos_csv) != 10 or any(len(fila) != 20 for fila in datos_csv):
            raise ValueError("El archivo CSV no tiene las dimensiones requeridas (10x20).")
        
        print("El archivo CSV se cargó con éxito como matriz 10x20.")
    except FileNotFoundError:
        print(f'No se encontró el archivo "{ruta_csv}".')
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Ocurrió un error al cargar el archivo CSV: {e}")
    
    return datos_csv


def buscar_palabra_horizontal(matriz, palabra):
    """
    Busca una palabra horizontalmente en la matriz.
    
    Parametro: Matriz y palabra a buscar.
    Retorna: Lista de tuplas (palabra, "HORIZONTAL") si se encuentra.
    """
    resultados = []
    for fila in matriz:
        fila_str = "".join(fila)
        if palabra in fila_str:
            resultados.append((palabra, "HORIZONTAL"))
    return resultados


def buscar_palabra_vertical(matriz, palabra):
    """
    Busca una palabra verticalmente en la matriz.
    
    Parametro: Matriz y palabra a buscar.
    Retorna: Lista de tuplas (palabra, "VERTICAL") si se encuentra.
    """
    resultados = []
    if not matriz or not matriz[0]:
        return resultados
    
    num_columnas = len(matriz[0])
    for col in range(num_columnas):
        columna_str = "".join([matriz[fila][col] for fila in range(len(matriz))])
        if palabra in columna_str:
            resultados.append((palabra, "VERTICAL"))
    
    return resultados


def buscar_todas_palabras(matriz, palabras):
    """
    Busca todas las palabras en la matriz (horizontal y vertical).
    
    Parametro: Matriz y lista de palabras a buscar.
    Retorna: Lista de tuplas con palabras encontradas y su modo.
    """
    resultados = []
    for palabra in palabras:
        resultados.extend(buscar_palabra_horizontal(matriz, palabra))
        resultados.extend(buscar_palabra_vertical(matriz, palabra))
    return resultados


def contar_palabras(resultados):
    """
    Cuenta la cantidad de palabras encontradas por modo.
    
    Parametro: Lista de tuplas con palabras y modo.
    Retorna: Diccionario con conteo por modo.
    """
    conteo = {"HORIZONTAL": 0, "VERTICAL": 0}
    for _, modo in resultados:
        conteo[modo] += 1
    return conteo


def analizar_palabras(resultados):
    """
    Analiza las palabras para obtener la más larga (vocales) y más corta (consonantes).
    
    Parametro: Lista de tuplas con palabras encontradas.
    Retorna: Diccionario con análisis.
    """
    palabras = [palabra for palabra, _ in resultados]
    if not palabras:
        return None
    
    palabra_mas_larga = max(palabras, key=len)
    palabra_mas_corta = min(palabras, key=len)
    
    vocales = "AEIOUaeiou"
    consonantes = "BCDFGHJKLMNPQRSTVWXYZbcdfghjklmnpqrstvwxyz"
    
    cantidad_vocales = sum(1 for letra in palabra_mas_larga if letra in vocales)
    cantidad_consonantes = sum(1 for letra in palabra_mas_corta if letra in consonantes)
    
    return {
        "mas_larga": (palabra_mas_larga, cantidad_vocales),
        "mas_corta": (palabra_mas_corta, cantidad_consonantes),
    }


def mostrar_menu():
    """
    Muestra el menú de opciones.
    """
    print("""
--- MENU ---
1) Cargar archivo CSV
2) Buscar palabras
3) Contar palabras horizontales y verticales
4) Analizar palabras encontradas
5) Salir
""")