# Assumptions (Task 5)
- The LLM is responsible for selecting functions; Python performs the actual operations.
- All function arguments must pass validation before execution.
- Amounts are in Indian rupees.
- Downtime is limited to 8760 hours (one year) per calculation.
- Maintenance reports are English text of 20 to 5000 characters.
- The application is used by one user at a time from the command line.

# Assumptions (Task 3)
- The AI4I 2020 dataset (synthetic) represents the equipment's operating conditions well enough for a demonstration.
- `Machine failure` is the binary target.
- Failure-type flags are not known at prediction time, so they are excluded.
- Records are independent, so a stratified random 80/20 split is acceptable.
- A probability of 0.5 or more is reported as a failure; real costs are unknown.
