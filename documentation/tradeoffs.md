# Trade-offs (Task 5)
| Decision | Alternative | Reason |
|---|---|---|
| Direct SDK calls | Agent framework such as LangChain | Three tools do not need one, and the flow stays easy to follow |
| Pydantic strict mode | Lenient type conversion | Rejects values such as "5" instead of guessing |
| Extractive summary | LLM summary | Predictable and testable offline, but can miss important sentences |
| JSON log file | Database | Easy to inspect, but not safe for concurrent writes |
| Command line | Web interface | Less to build for a demonstration |

# Trade-offs (Task 3)
| Decision | Alternative | Reason |
|---|---|---|
| Logistic Regression as baseline | SVM | Required by the brief; simple to interpret |
| Random Forest | Single decision tree | Captures non-linear effects with less variance |
| Class weights | SMOTE oversampling | No synthetic rows or extra library |
| F1 for tuning | Accuracy | Failures are rare, so accuracy misleads |
| Pipeline preprocessing | Scaling the whole dataset | Avoids data leakage |
| Permutation importance | Built-in forest importance | Comparable across both model types |
