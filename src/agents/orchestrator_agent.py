import yaml
from agents.base_agent import Agent
from agents.expert_agent import ExpertAgent
from agents.reviewer_agent import ReviewerAgent
from agents.test_agent import TestAgent
from rag.local_rag import RAGManager

class OrchestratorAgent(Agent):
    """
    Agente orquestador que coordina el flujo de trabajo entre los otros agentes.
    """
    def __init__(self, nombre: str, config_path: str = 'config.yaml', max_intentos: int = 3):
        super().__init__(nombre)
        self.max_intentos = max_intentos
        self.config = self._cargar_config(config_path)

    def _cargar_config(self, path: str) -> dict:
        """Carga la configuración del sistema desde un archivo YAML."""
        try:
            with open(path, 'r') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            print(f"Error: Archivo de configuración no encontrado en '{path}'")
            return None
        except Exception as e:
            print(f"Error al cargar o parsear el archivo de configuración: {e}")
            return None

    def _identificar_dominio(self, descripcion_tarea: str) -> str:
        """
        Identifica el dominio técnico de la tarea buscando palabras clave en la descripción.
        """
        descripcion_lower = descripcion_tarea.lower()
        for dominio_nombre in self.config.get('dominios', {}):
            if dominio_nombre in descripcion_lower:
                return dominio_nombre
        return None

    def ejecutar(self, tarea: dict) -> dict:
        """
        Ejecuta el flujo de trabajo completo para una tarea.
        'tarea' debe contener 'descripcion'.
        """
        if not self.config:
            return {"exito": False, "mensaje": "El sistema no pudo cargar la configuración."}

        descripcion = tarea["descripcion"]
        print(f"[{self.nombre}] iniciando nueva tarea: '{descripcion}'")

        dominio_nombre = self._identificar_dominio(descripcion)
        if not dominio_nombre:
            return {"exito": False, "mensaje": "No se pudo identificar el dominio de la tarea."}

        domain_config = self.config['dominios'][dominio_nombre]
        print(f"[{self.nombre}] Dominio identificado: {dominio_nombre}")

        # 1. Inicializar agentes y RAG
        knowledge_path = domain_config["knowledge_base"]
        rag_manager = RAGManager(knowledge_path)
        if not rag_manager.knowledge_base:
             return {"exito": False, "mensaje": f"No se pudo cargar la base de conocimiento desde '{knowledge_path}'."}

        agente_experto = ExpertAgent("Experto en " + dominio_nombre.capitalize(), dominio_nombre, rag_manager)
        agente_revisor = ReviewerAgent("Revisor Técnico")
        agente_pruebas = TestAgent("Agente de Pruebas", domain_config=domain_config)

        codigo_actual = ""
        feedback_para_experto = ""

        for intento in range(1, self.max_intentos + 1):
            print(f"\n--- INTENTO {intento}/{self.max_intentos} ---")

            # 2. Generar código
            resultado_experto = agente_experto.ejecutar({"descripcion": descripcion, "feedback": feedback_para_experto})
            if not resultado_experto["exito"]:
                return {"exito": False, "mensaje": "El agente experto no pudo generar el código."}
            codigo_actual = resultado_experto["codigo_generado"]

            # 3. Revisar código
            resultado_revision = agente_revisor.ejecutar({"codigo_generado": codigo_actual})
            if not resultado_revision["aprobado"]:
                feedback_para_experto = f"Revisión fallida: {resultado_revision['comentarios']}"
                continue # Reintentar

            # 4. Probar código
            extension = domain_config.get("extension", "txt")
            nombre_archivo = f"tarea_intento_{intento}.{extension}"
            resultado_pruebas = agente_pruebas.ejecutar({
                "codigo_generado": codigo_actual,
                "dominio": dominio_nombre,
                "nombre_archivo": nombre_archivo
            })

            if resultado_pruebas["exito"]:
                print(f"\n✅ TAREA COMPLETADA CON ÉXITO en el intento {intento}")
                return {
                    "exito": True,
                    "mensaje": "La tarea se completó y validó exitosamente.",
                    "intentos": intento,
                    "resultado": {
                        "codigo_fuente": codigo_actual,
                        "archivo_compilado": resultado_pruebas.get("archivo_compilado"),
                        "informe_validacion": resultado_pruebas["informe"]
                    }
                }
            else:
                feedback_para_experto = f"Prueba fallida en el intento {intento}. Error:\n{resultado_pruebas.get('error', 'Desconocido')}"

        print(f"\n❌ TAREA FALLIDA después de {self.max_intentos} intentos.")
        return {
            "exito": False,
            "mensaje": f"No se pudo completar la tarea después de {self.max_intentos} intentos.",
            "intentos": self.max_intentos,
            "ultimo_informe": feedback_para_experto
        }
