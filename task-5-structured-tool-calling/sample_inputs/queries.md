# Sample inputs
## Normal
1. Calculate 5 hours of downtime at ₹2,000 per hour
2. Estimate repair cost with ₹5,000 parts and ₹3,000 labour
3. Summarize this maintenance report: Pump P-101 showed high vibration during the morning shift. The technician found a damaged bearing. The bearing was replaced and the pump was restarted. The canteen was closed that day. Recommend a vibration check next week.
4. What is preventive maintenance? (no tool expected)

## Edge cases
1. Calculate downtime for -4 hours at ₹2,000 per hour (the model may refuse before calling a tool)
2. `{"hours": -4, "cost_per_hour": 2000}` sent to validation (rejected)
3. `{"hours": "five", "cost_per_hour": 2000}` sent to validation (rejected)

Outputs are in `../outputs/sample_output.json`.
