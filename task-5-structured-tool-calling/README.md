# Structured Tool Calling

An LLM picks a Python function, its arguments are validated with Pydantic, the function runs, and the run is logged.

## Workflow
User request -> LLM selects a tool -> JSON arguments -> schema validation -> Python runs -> result goes back to the LLM -> log

## Tools
| Tool | Inputs | Output |
|---|---|---|
| calculate_downtime | hours, cost_per_hour | total_cost |
| estimate_repair_cost | parts_cost, labor_cost | repair_cost |
| generate_summary | report_text, max_sentences (optional) | summary (extractive, no LLM) |

## Setup
1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your API key (a free Groq key works; any OpenAI-compatible provider can be set instead).
3. `python -m unittest` (offline tests)
4. `python main.py --demo` (fills `outputs/sample_output.json`)
5. `python main.py` (interactive)

Run `python validation_demo.py` to see invalid inputs rejected and logged.

## Safety
Only the three listed functions can run. No `eval()`. Invalid arguments are rejected before execution. API keys are not logged, but user queries are, so do not type secrets.
