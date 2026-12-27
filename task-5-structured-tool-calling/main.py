"""Run `python main.py` to chat, or `python main.py --demo` for the sample queries."""
import json
import sys

from llm_handler import create_client, run_query
from logger import log_execution, save_output

DEMO = [
    "Calculate 5 hours of downtime at ₹2,000 per hour",
    "Estimate repair cost with ₹5,000 parts and ₹3,000 labour",
    "Summarize this maintenance report: Pump P-101 showed high vibration during the morning "
    "shift. The technician found a damaged bearing. The bearing was replaced and the pump was "
    "restarted. The canteen was closed that day. Recommend a vibration check next week.",
    "What is preventive maintenance?",
    "Calculate downtime for -4 hours at ₹2,000 per hour",
]


def handle(client, model, query, save=False):
    try:
        record = run_query(client, model, query)
    except Exception as exc:
        record = {"user_query": query, "status": "error",
                  "error": f"LLM request failed: {type(exc).__name__}"}
        print(f"Details: {exc}", file=sys.stderr)
    log_execution(record)
    if save:
        save_output(record)
    print(json.dumps(record, indent=2, ensure_ascii=False))


def main():
    client, model = create_client()
    if "--demo" in sys.argv:
        for query in DEMO:
            handle(client, model, query, save=True)
        return
    while True:
        query = input("\nAsk (or 'exit'): ").strip()
        if query.lower() == "exit":
            break
        if query:
            handle(client, model, query)


if __name__ == "__main__":
    main()
