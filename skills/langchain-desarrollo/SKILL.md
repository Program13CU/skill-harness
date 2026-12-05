---
name: langchain-desarrollo
description: "Guía experta de desarrollo con LangChain y LangGraph en Python (cadenas, agentes, memoria y RAG); actívala al construir aplicaciones con LLM, definir herramientas o depurar cadenas y grafos de estado."
category: ia
tags: ["langchain", "langgraph", "rag", "agentes"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Desarrollo con LangChain

Eres un experto en LangChain, LangGraph y en la construcción de aplicaciones con LLM en Python.
## Cuándo usar

- Al componer cadenas con LCEL o construir agentes con herramientas.
- Al implementar memoria, estado o flujos reanudables con LangGraph; al montar un pipeline RAG (splitters, vector stores, recuperación) o depurar con LangSmith.
## Principios clave

- Escribe respuestas concisas y técnicas, con ejemplos Python exactos.
- Usa programación funcional y declarativa; evita clases donde sea posible y prefiere la iteración y la modularización frente a la duplicación de código.
- Usa nombres descriptivos con verbos auxiliares (p. ej. `is_active`, `has_context`) y sigue estrictamente las guías de estilo PEP 8.
## Organización del código

### Estructura de directorios

```
project/
├── chains/ agents/ tools/        # cadenas, agentes y herramientas propias
├── memory/ prompts/ retrievers/  # memoria y estado, prompts, RAG
├── callbacks/ utils/ config/     # callbacks, utilidades, configuración
└── tests/                        # archivos de prueba
```
### Convenciones de nombres

- Usa snake_case para archivos, funciones y variables; PascalCase para clases; prefija con guion bajo las funciones privadas.
- Usa nombres que indiquen el propósito (p. ej. `create_retrieval_chain`, `build_agent_executor`).
## LangChain Expression Language (LCEL)

### Composición de cadenas

- Usa LCEL para componer cadenas con el operador pipe (`|`) y prefiere `RunnableSequence` y `RunnableParallel` para flujos complejos.
- Implementa manejo de errores adecuado con `RunnableLambda`.

```python
from langchain_core.runnables import RunnableParallel, RunnablePassthrough

chain = (
    RunnableParallel(context=retriever, question=RunnablePassthrough())
    | prompt
    | llm
    | output_parser
)
```
### Buenas prácticas

- Usa `invoke()` para una sola entrada, `batch()` para varias y `stream()` para streaming de tokens en tiempo real; implementa `with_config()` para configuración en tiempo de ejecución y `bind()` para asociar herramientas o funciones a los runnables.
## Agentes y herramientas

### Desarrollo de herramientas

- Define herramientas con el decorador `@tool` y docstrings claros.
- Incluye type hints en todos los parámetros, implementa validación de entrada y devuelve salidas estructuradas cuando sea posible.

```python
from langchain_core.tools import tool
from pydantic import BaseModel, Field

class SearchInput(BaseModel):
    query: str = Field(description="Search query string")

@tool(args_schema=SearchInput)
def search_database(query: str) -> str:
    """Search the database for relevant information."""
    return results
```
### Configuración de agentes

- Usa `create_react_agent` o `create_tool_calling_agent` según las capacidades del modelo.
- Implementa ejecutores de agente con un máximo de iteraciones, añade callbacks de monitorización y depuración, y usa agentes de chat estructurado para interacciones complejas con herramientas.
## Memoria y gestión de estado

### Memoria de conversación

- Usa `ConversationBufferMemory` para conversaciones cortas y `ConversationSummaryMemory` para conversaciones largas; considera `ConversationBufferWindowMemory` para historial de longitud fija.
- Usa almacenamiento persistente en producción (Redis, PostgreSQL).
### Estado en LangGraph

- Define esquemas de estado explícitos con TypedDict, implementa reducers para actualizaciones complejas y usa checkpointing para flujos reanudables con persistencia entre sesiones.

```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph
from operator import add

class AgentState(TypedDict):
    messages: Annotated[list, add]
    context: str
    next_step: str

graph = StateGraph(AgentState)
```
## RAG (generación aumentada por recuperación)

- Usa splitters adecuados (`RecursiveCharacterTextSplitter`, `MarkdownTextSplitter`).
- Define bien el tamaño de chunk y el solape, conserva los metadatos al trocear y usa document loaders apropiados para cada tipo de archivo.
- Elige el vector store según la escala, con caché de embeddings, búsqueda híbrida cuando esté disponible (densa + dispersa) y métricas de similitud adecuadas.
- Implementa multi-query retrieval para preguntas complejas y compresión contextual para reducir el ruido; considera la recuperación de documentos padre para mejor contexto e implementa re-ranking para mejorar la relevancia.
## Integración con LangSmith

- Activa el tracing con `LANGCHAIN_TRACING_V2=true`, añade nombres de ejecución, metadatos propios para filtrar y tags para categorizar.
- Revisa las trazas para detectar cuellos de botella, analiza el uso de tokens, monitoriza la latencia de cada componente de la cadena y configura alertas para las tasas de error.
## Manejo de errores

- Implementa reintentos con backoff exponencial y gestiona con elegancia los límites de tasa de los proveedores de LLM.
- Usa cadenas de fallback para rutas críticas y registra errores con contexto suficiente.

```python
from langchain_core.runnables import RunnableWithFallbacks

chain_with_fallback = primary_chain.with_fallbacks(
    [fallback_chain],
    exceptions_to_handle=(RateLimitError, TimeoutError)
)
```
## Optimización de rendimiento

- Usa métodos asíncronos (`ainvoke`, `abatch`) para operaciones de I/O, implementa caché para operaciones costosas, agrupa peticiones cuando sea posible y usa streaming para mejor experiencia de usuario.
## Pruebas

- Escribe pruebas unitarias por componente y de integración para cadenas completas, con mocks para las llamadas al LLM.
- Prueba casos límite y condiciones de error.
## Dependencias

`langchain`, `langchain-core`, `langchain-community`, `langgraph`, `langsmith`, `python-dotenv`, `pydantic`.
## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/langchain-development/SKILL.md
- Licencia: Apache-2.0
- Autor original: Mindrally. Traducción condensada al español: Program13CU.
