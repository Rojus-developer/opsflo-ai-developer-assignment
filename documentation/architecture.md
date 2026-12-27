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

# Architecture (Task 3)

```mermaid
flowchart TD
    A[CSV sensor data] --> B[Clean and drop leakage columns]
    B --> C[Feature engineering]
    C --> D[Stratified 80/20 split]
    D --> E[Pipeline: impute, scale, encode]
    E --> F[Logistic Regression / Random Forest]
    F --> G[Cross-validation and test evaluation]
    G --> H[Saved model]
    I[New readings] --> J[Validate]
    J --> K[Feature engineering]
    K --> H
    H --> L[Failure probability]
```
