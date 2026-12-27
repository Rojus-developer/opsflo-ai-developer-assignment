# OpsFlo AI Developer Intern Assignment

## Overview
My implementation of the OpsFlo AI Developer Intern Technical Assessment.

## Selected Tasks
- Task 5: Structured Tool Calling (`task-5-structured-tool-calling/`)

## Technologies Used
Python, Pydantic, OpenAI Python SDK (with Groq's OpenAI-compatible API), python-dotenv

## Prerequisites
Python, Git and an API key for an OpenAI-compatible provider that supports tool calling.

## Folder Structure
```
task-5-structured-tool-calling/   code, tests, sample inputs and outputs, logs
documentation/                    assumptions, trade-offs, improvements, architecture
```

## Installation
1. Clone the repository.
2. `python -m venv .venv` and activate it.
3. `python -m pip install -r requirements.txt`
4. `cd task-5-structured-tool-calling`, copy `.env.example` to `.env` and add your API key.

## How to Run
```
python main.py --demo        # sample queries
python main.py               # interactive
python validation_demo.py    # invalid input handling
```

## Testing
`python -m unittest` (runs offline, no API key needed)

## Sample Inputs and Outputs
See `sample_inputs/` and `outputs/sample_output.json` inside the task folder.

## Architecture, Assumptions and Trade-offs
See the `documentation/` folder.
