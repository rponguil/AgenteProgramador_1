import os
import sys
from pprint import pprint

# Añadir src al path para poder importar los módulos
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from agents.orchestrator_agent import OrchestratorAgent

def main():
    """
    Punto de entrada principal para ejecutar el sistema de agentes.
    """
    # Tarea definida por el usuario, más explícita para guiar al sistema
    tarea_descripcion = "Crea un documento LaTeX completo tipo 'article' que contenga una sección con una tabla y otra sección con una ecuación."

    # Inicializar el agente orquestador
    orquestador = OrchestratorAgent(nombre="Orquestador Principal")

    # Ejecutar la tarea
    resultado_final = orquestador.ejecutar({"descripcion": tarea_descripcion})

    # Imprimir el resultado final de forma legible
    print("\n\n--- RESULTADO FINAL DE LA EJECUCIÓN ---")
    pprint(resultado_final)

    if resultado_final.get("exito"):
        print("\n🎉 ¡La tarea se ha completado con éxito! 🎉")
        resultado = resultado_final.get("resultado", {})
        ruta_pdf = resultado.get("archivo_compilado")
        if ruta_pdf and os.path.exists(ruta_pdf):
            print(f"El resultado final se encuentra en: {ruta_pdf}")
            # Mostrar también el contenido del informe de validación
            print("\n--- INFORME DE VALIDACIÓN ---")
            print(resultado.get("informe_validacion", "No disponible."))
        else:
            print("No se encontró el archivo PDF final, pero la compilación fue exitosa.")
    else:
        print("\n😔 La tarea ha fallado. Revisa los logs para más detalles.")
        print("\n--- ÚLTIMO INFORME ---")
        pprint(resultado_final.get("ultimo_informe"))


if __name__ == "__main__":
    main()
