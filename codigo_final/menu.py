from funciones import *

def main():
    matriz = []
    resultados = []
    palabras_a_buscar = ["LENGUAJE", "PYTHON", "PROGRAMACION", "UTNFRBA"]
    
    while True:
        mostrar_menu()
        opcion = input("Ingrese una de las opciones: ")
        
        match opcion:
            case "1":
                ruta_archivo = input("Ingrese la ruta del archivo CSV: ")
                matriz = cargar_csv(ruta_archivo)
                
            case "2":
                if not matriz:
                    print("Primero cargue el archivo CSV.")
                else:
                    resultados = buscar_todas_palabras(matriz, palabras_a_buscar)
                    if resultados:
                        print("\nPALABRA | MODO")
                        for palabra, modo in resultados:
                            print(f"{palabra} | {modo}")
                    else:
                        print("No se encontraron palabras.")
                        
            case "3":
                if not resultados:
                    print("Primero busque palabras.")
                else:
                    conteo = contar_palabras(resultados)
                    print("\nMODO | CANTIDAD")
                    for modo, cantidad in conteo.items():
                        print(f"{modo} | {cantidad}")
                        
            case "4":
                if not resultados:
                    print("Primero busque palabras.")
                else:
                    analisis = analizar_palabras(resultados)
                    if analisis:
                        print(f"\nLa palabra más larga es '{analisis['mas_larga'][0]}' con {analisis['mas_larga'][1]} vocales.")
                        print(f"La palabra más corta es '{analisis['mas_corta'][0]}' con {analisis['mas_corta'][1]} consonantes.")
                    else:
                        print("No hay palabras para analizar.")
                        
            case "5":
                print("Saliendo...")
                break
                
            case _:
                print("Ingrese una opción válida!")


if __name__ == "__main__":
    main()