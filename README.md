# Sistema de Agentes de IA Autónomos para Tareas Técnicas

Este proyecto es una implementación de un sistema de agentes de IA autónomos y especializados, diseñado para realizar tareas técnicas en dominios como LaTeX, Python, etc. El sistema opera principalmente en un entorno local, es modular y extensible.

## Arquitectura

El sistema se basa en una arquitectura de agentes cooperativos, donde cada agente tiene un rol específico:

- **Agente Orquestador**: Coordina todo el flujo de trabajo, desde la interpretación de la tarea hasta la entrega final.
- **Agente Experto de Dominio**: Genera el código o contenido técnico solicitado (ej. código LaTeX), utilizando una base de conocimiento local (RAG).
- **Agente Revisor Técnico**: Realiza una validación preliminar del código generado.
- **Agente de Pruebas**: Compila, ejecuta o simula el código para verificar su validez y corrección.

## Flujo de Trabajo

1.  **Entrada**: Se ejecuta `main.py` con una descripción de la tarea.
2.  **Coordinación**: El `Agente Orquestador` identifica el dominio (ej. "latex") y activa a los agentes correspondientes.
3.  **Generación**: El `Agente Experto` consulta la base de conocimiento (`knowledge_base/`) y genera el código inicial.
4.  **Revisión y Prueba**: El `Agente Revisor` y el `Agente de Pruebas` validan el código.
5.  **Ciclo de Corrección**: Si se encuentran errores, el ciclo se repite hasta un máximo de intentos.
6.  **Entrega**: Si la validación es exitosa, el sistema entrega los artefactos resultantes (ej. un archivo `.pdf`) en el directorio `workspace/`.

## Estructura del Proyecto

```
.
├── config.yaml             # Archivo de configuración de dominios
├── knowledge_base/         # Bases de conocimiento para el RAG
│   ├── latex_knowledge.json
│   └── python_knowledge.json
├── main.py                 # Punto de entrada para ejecutar el sistema
├── README.md               # Documentación del proyecto
├── src/                    # Código fuente
│   ├── agents/             # Implementación de los agentes
│   ├── rag/                # Implementación del RAG local
│   └── tools/              # Herramientas base (sistema de archivos, shell)
└── workspace/              # Directorio de salida para tareas y artefactos
```

## Cómo Usar el Sistema

### Requisitos

- Python 3
- Dependencias de Python: `pip install pyyaml`
- Dependencias del sistema: Para el dominio LaTeX, se requiere `pdflatex` (`sudo apt-get install texlive-latex-base`).

### Ejecución

Para ejecutar una tarea, modifica la variable `tarea_descripcion` en `main.py` y luego ejecuta el script:

```bash
python3 main.py
```

Los resultados y archivos generados aparecerán en el directorio `workspace/`.

## Cómo Extender el Sistema

El sistema está diseñado para ser fácilmente extensible a nuevos dominios técnicos. Sigue estos pasos:

1.  **Crear una Base de Conocimiento**: Añade un nuevo archivo JSON en `knowledge_base/` para tu nuevo dominio (ej. `verilog_knowledge.json`). Sigue la estructura de los archivos existentes.

2.  **Actualizar la Configuración**: Abre `config.yaml` y añade una nueva entrada bajo la sección `dominios`. Define el nombre, la extensión de archivo, la ruta a la base de conocimiento y los comandos de validación.

    ```yaml
    dominios:
      # ... otros dominios
      verilog:
        nombre: verilog
        extension: v
        knowledge_base: knowledge_base/verilog_knowledge.json
        validation_commands:
          - ["iverilog", "-o", "{workspace}/output", "{filepath}"]
          - ["vvp", "{workspace}/output"]
    ```
    Los placeholders `{workspace}` y `{filepath}` serán reemplazados por el `Agente de Pruebas` en tiempo de ejecución.

3.  **Instalar Herramientas de Validación**: Asegúrate de que los comandos de validación (ej. `iverilog`) estén instalados en el entorno.

4.  **¡Listo!**: Ahora puedes escribir una descripción de tarea en `main.py` que incluya la palabra clave de tu nuevo dominio (ej. "Crea un módulo verilog...") y el sistema lo manejará automáticamente.
