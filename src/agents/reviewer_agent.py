from agents.base_agent import Agent

class ReviewerAgent(Agent):
    """
    Agente que revisa el código en busca de errores, malas prácticas o
    inconsistencias antes de enviarlo a la fase de pruebas.
    """
    def __init__(self, nombre: str):
        super().__init__(nombre)

    def ejecutar(self, tarea: dict) -> dict:
        """
        Ejecuta la tarea de revisión.
        'tarea' debe contener 'codigo_generado'.
        En esta versión, la revisión es un placeholder.
        """
        codigo = tarea["codigo_generado"]
        print(f"[{self.nombre}] recibiendo tarea: Revisar código.")

        # Placeholder para lógica de revisión.
        # Podría usar linters, tree-sitter para analizar el AST, o reglas regex.
        # Por ahora, simplemente aprobamos el código.
        errores = []
        if not codigo or not codigo.strip():
            errores.append("El código generado está vacío.")

        if errores:
            print(f"[{self.nombre}] se encontraron errores: {errores}")
            return {"aprobado": False, "comentarios": errores}
        else:
            print(f"[{self.nombre}] revisión aprobada.")
            return {"aprobado": True, "comentarios": []}
