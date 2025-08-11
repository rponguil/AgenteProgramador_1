import os

def leer_archivo(ruta: str) -> str:
    """
    Lee el contenido de un archivo y lo devuelve como una cadena.
    """
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: El archivo en la ruta '{ruta}' no fue encontrado."
    except Exception as e:
        return f"Error al leer el archivo '{ruta}': {e}"

def escribir_archivo(ruta: str, contenido: str) -> None:
    """
    Escribe el contenido en un archivo. Crea los directorios si no existen.
    """
    try:
        # Asegurarse de que el directorio de destino exista
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"Archivo escrito exitosamente en '{ruta}'")
    except Exception as e:
        print(f"Error al escribir el archivo '{ruta}': {e}")
