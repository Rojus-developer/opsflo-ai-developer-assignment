"""Looks up the requested tool, validates its arguments, then runs it. No eval()."""
import json

from pydantic import ValidationError

from functions import calculate_downtime, estimate_repair_cost, generate_summary
from schemas import DowntimeInput, RepairCostInput, SummaryInput

TOOLS = {
    "calculate_downtime": (calculate_downtime, DowntimeInput,
                           "Calculate total equipment downtime cost."),
    "estimate_repair_cost": (estimate_repair_cost, RepairCostInput,
                             "Calculate the total repair expense."),
    "generate_summary": (generate_summary, SummaryInput,
                         "Summarize a maintenance report."),
}


def tool_definitions() -> list:
    return [{"type": "function",
             "function": {"name": name, "description": desc,
                          "parameters": schema.model_json_schema()}}
            for name, (_, schema, desc) in TOOLS.items()]


def execute_tool(name: str, raw_arguments: str) -> dict:
    def error(message):
        return {"tool_name": name, "status": "error", "error": message}

    if name not in TOOLS:
        return error("Unknown tool")
    function, schema, _ = TOOLS[name]
    try:
        validated = schema.model_validate(json.loads(raw_arguments))
    except json.JSONDecodeError:
        return error("Arguments are not valid JSON")
    except ValidationError as exc:
        return error([{"field": ".".join(map(str, e["loc"])), "message": e["msg"]}
                      for e in exc.errors()])
    try:
        result = function(**validated.model_dump())
    except Exception as exc:
        return error(f"Execution failed: {exc}")
    return {"tool_name": name, "status": "success", "result": result}
