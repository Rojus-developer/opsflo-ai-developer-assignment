"""Appends each run to logs/execution_logs.json. API keys are never passed in."""
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).parent
LOG_FILE = BASE / "logs" / "execution_logs.json"
OUTPUT_FILE = BASE / "outputs" / "sample_output.json"


def _append(path: Path, entry: dict):
    path.parent.mkdir(exist_ok=True)
    try:
        entries = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        entries = []
    entries.append(entry)
    path.write_text(json.dumps(entries, indent=2, ensure_ascii=False), encoding="utf-8")


def log_execution(record: dict):
    _append(LOG_FILE, {"timestamp": datetime.now(timezone.utc).isoformat(), **record})


def save_output(record: dict):
    _append(OUTPUT_FILE, record)
