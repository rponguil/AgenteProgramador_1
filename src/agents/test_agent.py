import os
from agents.base_agent import Agent
from tools.file_system import escribir_archivo
from tools.shell import ejecutar_comando

class TestAgent(Agent):
    """
    Agente de pruebas que compila o ejecuta código para validarlo.
    """
    def __init__(self, nombre: str, domain_config: dict, workspace_dir: str = "workspace"):
        super().__init__(nombre)
        self.workspace_dir = workspace_dir
        self.domain_config = domain_config

        # Limpiar el directorio de trabajo al iniciar para evitar resultados de ejecuciones anteriores
        if os.path.exists(self.workspace_dir):
            for f in os.listdir(self.workspace_dir):
                os.remove(os.path.join(self.workspace_dir, f))
        else:
            os.makedirs(self.workspace_dir, exist_ok=True)

    def _get_comandos_validacion(self, archivo_path: str) -> list:
        """
        Construye los comandos de validación a partir de la configuración del dominio.
        """
        comandos_config = self.domain_config.get("validation_commands", [])
        comandos_formateados = []
        for cmd_template in comandos_config:
            cmd = [arg.format(workspace=self.workspace_dir, filepath=archivo_path) for arg in cmd_template]
            comandos_formateados.append(cmd)
        return comandos_formateados

    def ejecutar(self, tarea: dict) -> dict:
        """
        Ejecuta la tarea de prueba.
        'tarea' debe contener 'codigo_generado', 'dominio', y 'nombre_archivo'.
        """
        codigo = tarea["codigo_generado"]
        dominio = tarea["dominio"]
        nombre_archivo = tarea["nombre_archivo"]
        archivo_path = os.path.join(self.workspace_dir, nombre_archivo)

        print(f"[{self.nombre}] recibiendo tarea: Probar archivo '{nombre_archivo}' para dominio '{dominio}'")

        # 1. Escribir el código a un archivo
        escribir_archivo(archivo_path, codigo)

        # 2. Obtener y ejecutar los comandos de validación
        comandos = self._get_comandos_validacion(archivo_path)
        if not comandos:
            return {"exito": False, "informe": f"No hay un método de validación definido para el dominio '{dominio}'."}

        informe_final = ""
        for comando in comandos:
            print(f"[{self.nombre}] ejecutando comando: {' '.join(comando)}")
            resultado = ejecutar_comando(comando)

            # Construir el informe con todos los detalles
            informe_comando = f"--- Comando: {' '.join(comando)} ---\n"
            informe_comando += f"CÓDIGO DE RETORNO: {resultado['returncode']}\n"
            informe_comando += f"\n--- STDOUT ---\n{resultado['stdout']}\n"
            informe_comando += f"\n--- STDERR ---\n{resultado['stderr']}\n"
            informe_final += informe_comando

            if not resultado["exito"]:
                print(f"[{self.nombre}] fallo en la prueba.")
                return {"exito": False, "informe": informe_final, "error": resultado['stderr']}

        print(f"[{self.nombre}] prueba exitosa.")
        # El nombre del archivo compilado es el mismo pero con extensión .pdf para LaTeX
        archivo_compilado_base = os.path.splitext(nombre_archivo)[0]
        archivo_compilado_path = os.path.join(self.workspace_dir, f"{archivo_compilado_base}.pdf")

        if dominio == "latex" and os.path.exists(archivo_compilado_path):
             return {"exito": True, "informe": informe_final, "archivo_compilado": archivo_compilado_path}

        return {"exito": True, "informe": informe_final, "archivo_compilado": None}
