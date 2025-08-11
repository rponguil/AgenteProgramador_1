from abc import ABC, abstractmethod

class Agent(ABC):
    """
    Clase base abstracta para todos los agentes del sistema.
    """
    def __init__(self, nombre: str):
        self.nombre = nombre

    @abstractmethod
    def ejecutar(self, tarea: dict) -> dict:
        """
        Ejecuta la tarea asignada al agente.
        La estructura de 'tarea' y el diccionario de retorno dependerán del agente específico.
        """
        pass

    def __str__(self):
        return f"Agente({self.nombre})"
