from agents.base_agent import Agent
from rag.local_rag import RAGManager

class ExpertAgent(Agent):
    """
    Agente experto en un dominio técnico específico.
    Utiliza RAG para consultar una base de conocimiento y generar código.
    """
    def __init__(self, nombre: str, dominio: str, rag_manager: RAGManager):
        super().__init__(nombre)
        self.dominio = dominio
        self.rag_manager = rag_manager

    def _generar_prompt(self, descripcion_tarea: str, fragmentos_rag: list) -> str:
        """
        Construye el prompt para el LLM a partir de la tarea y el contexto de RAG.
        """
        contexto_str = "\n\n---\n\n".join([f"Descripción: {f['descripción']}\nCódigo:\n{f['contenido']}" for f in fragmentos_rag])

        prompt = f"""
Eres un experto en {self.dominio}. Usa el siguiente contexto recuperado para generar código correcto.

Contexto:
{contexto_str}

Tarea:
{descripcion_tarea}

Instrucciones:
- Solo devuelve código.
- Usa buenas prácticas del dominio.
- Si es un documento completo, incluye preámbulo.
- No expliques.
- Formato limpio y listo para usar.

Respuesta:
"""
        return prompt

    def _llamar_llm(self, prompt: str) -> str:
        """
        (Placeholder) Simula una llamada a un LLM local.
        En una implementación real, aquí se llamaría a Ollama, Llama.cpp, etc.
        Para esta simulación, combinaremos fragmentos del RAG.
        """
        print("\n--- PROMPT PARA EL LLM ---")
        print(prompt)
        print("--- FIN PROMPT ---")

        # Simulación: Devolver el contenido del fragmento más relevante si la tarea lo menciona.
        # Esta es una simulación muy básica.
        if "tabla" in prompt.lower() and "ecuacion" in prompt.lower():
            # Tarea combinada
            doc_template = ""
            tabla_code = ""
            ecuacion_code = ""
            for frag in self.rag_manager.buscar("documento completo", self.dominio):
                if frag['tipo'] == 'documento_completo':
                    doc_template = frag['contenido']
            for frag in self.rag_manager.buscar("tabla", self.dominio):
                if frag['tipo'] == 'tabla':
                    tabla_code = frag['contenido']
            for frag in self.rag_manager.buscar("ecuacion", self.dominio):
                if frag['tipo'] == 'ecuacion':
                    ecuacion_code = frag['contenido']

            # Insertar tabla y ecuación en la plantilla
            if doc_template and tabla_code and ecuacion_code:
                codigo_intermedio = doc_template.replace("% Inserte aquí otros elementos como tablas o ecuaciones", f"\\section{{Tabla}}\n{tabla_code}\n\n\\section{{Ecuación}}\n{ecuacion_code}")
                return codigo_intermedio

        if "tabla" in prompt.lower():
            for frag in self.rag_manager.buscar("tabla", self.dominio):
                if frag['tipo'] == 'tabla':
                    return frag['contenido']
        if "ecuacion" in prompt.lower():
             for frag in self.rag_manager.buscar("ecuacion", self.dominio):
                if frag['tipo'] == 'ecuacion':
                    return frag['contenido']

        # Por defecto, devuelve la plantilla de documento completo
        for frag in self.rag_manager.buscar("documento completo", self.dominio):
             if frag['tipo'] == 'documento_completo':
                return frag['contenido']

        return f"% TODO: Implementar la generación de código para la tarea.\n% No se encontró un fragmento RAG adecuado para simular la respuesta."


    def ejecutar(self, tarea: dict) -> dict:
        """
        Ejecuta la tarea de generación de código.
        'tarea' debe contener 'descripcion'.
        """
        print(f"[{self.nombre}] recibiendo tarea: {tarea['descripcion']}")

        # 1. Buscar en RAG
        fragmentos_rag = self.rag_manager.buscar(tarea['descripcion'], self.dominio)

        # 2. Generar prompt
        prompt = self._generar_prompt(tarea['descripcion'], fragmentos_rag)

        # 3. Llamar al LLM (simulado)
        codigo_generado = self._llamar_llm(prompt)

        print(f"[{self.nombre}] ha generado el siguiente código:\n{codigo_generado}")

        return {"codigo_generado": codigo_generado, "exito": True}
