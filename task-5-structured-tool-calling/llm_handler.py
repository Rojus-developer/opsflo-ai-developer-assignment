"""Talks to any OpenAI-compatible provider."""
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from executor import execute_tool, tool_definitions

SYSTEM_PROMPT = (
    "You are a maintenance assistant. Call a tool only when the request needs it. "
    "For anything else, answer directly. If a required value is missing, ask for it "
    "instead of guessing. Amounts are in Indian rupees."
)


def create_client():
    load_dotenv()
    key = os.getenv("LLM_API_KEY")
    if not key:
        raise SystemExit("LLM_API_KEY is missing. Copy .env.example to .env and add your key.")
    client = OpenAI(api_key=key, base_url=os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1"))
    return client, os.getenv("LLM_MODEL", "openai/gpt-oss-120b")


def run_query(client, model: str, query: str) -> dict:
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": query}]
    reply = client.chat.completions.create(
        model=model, messages=messages, tools=tool_definitions(),
        tool_choice="auto", temperature=0,
    ).choices[0].message

    if not reply.tool_calls:
        return {"user_query": query, "selected_tool": None, "status": "no_tool_needed",
                "tool_calls": [], "final_response": reply.content}

    calls, tool_messages = [], []
    for call in reply.tool_calls:
        outcome = execute_tool(call.function.name, call.function.arguments)
        try:
            arguments = json.loads(call.function.arguments)
        except json.JSONDecodeError:
            arguments = call.function.arguments
        calls.append({"arguments": arguments, **outcome})
        tool_messages.append({"role": "tool", "tool_call_id": call.id,
                              "content": json.dumps(outcome)})

    messages.append({
        "role": "assistant", "content": reply.content or "",
        "tool_calls": [{"id": c.id, "type": "function",
                        "function": {"name": c.function.name, "arguments": c.function.arguments}}
                       for c in reply.tool_calls],
    })
    messages += tool_messages
    try:
        final = client.chat.completions.create(
            model=model, messages=messages, tools=tool_definitions(), temperature=0,
        ).choices[0].message.content
    except Exception as exc:  # keep the structured result even if this call fails
        final = f"Final response unavailable: {type(exc).__name__}"

    return {"user_query": query,
            "selected_tool": ", ".join(c["tool_name"] for c in calls),
            "status": "success" if all(c["status"] == "success" for c in calls) else "error",
            "tool_calls": calls, "final_response": final}
