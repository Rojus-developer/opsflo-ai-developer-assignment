from executor import execute_tool
from logger import log_execution, save_output

tests = [
    '{"hours": -4, "cost_per_hour": 2000}',
    '{"hours": "five", "cost_per_hour": 2000}',
]

for args in tests:
    outcome = execute_tool("calculate_downtime", args)
    record = {"user_query": "direct validation test", "arguments": args, **outcome}
    log_execution(record)
    save_output(record)
    print(outcome)