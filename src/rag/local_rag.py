import json
from tools.file_system import leer_archivo

class RAGManager:
    """
    Gestiona la Base de Conocimiento (RAG).
    En esta versión inicial, realiza una búsqueda simple por palabras clave.
    Una futura implementación debería usar embeddings vectoriales para búsqueda semántica.
    """
    def __init__(self, knowledge_base_path: str):
        self.knowledge_base = self._cargar_base_conocimiento(knowledge_base_path)

    def _cargar_base_conocimiento(self, path: str) -> list:
        """
        Carga la base de conocimiento desde un archivo JSON.
        """
        contenido = leer_archivo(path)
        if contenido.startswith("Error"):
            print(f"Error al cargar la base de conocimiento: {contenido}")
            return []
        return json.loads(contenido)

    def buscar(self, query: str, dominio: str = None) -> list:
        """
        Busca en la base de conocimiento fragmentos que coincidan con la consulta.
        La búsqueda es por palabras clave en la descripción y etiquetas.
        """
        query_terms = set(query.lower().split())
        resultados = []

        for fragmento in self.knowledge_base:
            if dominio and fragmento.get("dominio") != dominio:
                continue

            puntuacion = 0

            # Buscar en descripción
            descripcion_terms = set(fragmento.get("descripción", "").lower().split())
            puntuacion += len(query_terms.intersection(descripcion_terms))

            # Buscar en etiquetas
            etiquetas = [tag.lower() for tag in fragmento.get("etiquetas", [])]
            etiquetas_terms = set(etiquetas)
            puntuacion += len(query_terms.intersection(etiquetas_terms)) * 2 # Dar más peso a las etiquetas

            # Buscar en tipo
            if fragmento.get("tipo", "").lower() in query_terms:
                puntuacion += 3 # Dar aún más peso al tipo

            if puntuacion > 0:
                resultados.append({"puntuacion": puntuacion, "fragmento": fragmento})

        # Ordenar resultados por puntuación descendente
        resultados_ordenados = sorted(resultados, key=lambda x: x["puntuacion"], reverse=True)

        # Devolver solo los fragmentos
        return [res["fragmento"] for res in resultados_ordenados]
