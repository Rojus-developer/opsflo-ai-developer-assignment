# Architecture (Task 5)
```mermaid
flowchart TD
    A[User request] --> B[LLM]
    B -->|no tool needed| F[Final response]
    B -->|tool call| C[Pydantic validation]
    C -->|invalid| E[Structured error]
    C -->|valid| D[Python function]
    D --> G[Structured result]
    G --> H[LLM writes reply]
    E --> H
    H --> F
    F --> L[(Execution log)]
```
## Modules
- `main.py`: input and workflow control
- `llm_handler.py`: LLM communication
- `executor.py`: tool lookup, validation and execution
- `schemas.py`: input rules
- `functions.py`: the three tools
- `logger.py`: logs and sample outputs
