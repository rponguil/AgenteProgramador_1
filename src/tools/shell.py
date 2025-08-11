import subprocess
import sys

def ejecutar_comando(comando: list[str]) -> dict:
    """
    Ejecuta un comando en el shell y devuelve el resultado.
    """
    try:
        proceso = subprocess.run(
            comando,
            capture_output=True,
            text=True,
            check=False  # No lanzar excepción en códigos de retorno no cero
        )

        resultado = {
            "comando": " ".join(comando),
            "stdout": proceso.stdout,
            "stderr": proceso.stderr,
            "returncode": proceso.returncode,
            "exito": proceso.returncode == 0
        }
        return resultado

    except FileNotFoundError:
        return {
            "comando": " ".join(comando),
            "stdout": "",
            "stderr": f"Error: El comando '{comando[0]}' no fue encontrado. Asegúrate de que esté instalado y en el PATH.",
            "returncode": -1,
            "exito": False
        }
    except Exception as e:
        return {
            "comando": " ".join(comando),
            "stdout": "",
            "stderr": f"Error inesperado al ejecutar el comando: {e}",
            "returncode": -1,
            "exito": False
        }
