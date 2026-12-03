import csv, json, os
from dotenv import load_dotenv
from litellm import completion

load_dotenv(override=True)
MODEL = "gemini/gemini-3.5-flash-lite"  # Gemini supports native function calling

DATA = "data/pharmacy_stock.csv"

def load():
    with open(DATA, newline="") as f:
        return list(csv.DictReader(f))

def check_stock(item: str, strength: str = "") -> list[dict]:
    rows = [r for r in load() if item.lower() in r["item"].lower()]
    if strength:
        rows = [r for r in rows if strength.lower() in r["strength"].lower()]
    return rows

# JSON schema describing the tool to the model
TOOL_SCHEMAS = [{
    "type": "function",
    "function": {
        "name": "check_stock",
        "description": "Return stock rows whose item name contains item (and strength, if given).",
        "parameters": {
            "type": "object",
            "properties": {
                "item": {"type": "string", "description": "e.g. 'amoxicillin'"},
                "strength": {"type": "string", "description": "e.g. '500mg' (optional)"}
            },
            "required": ["item"]
        }
    }
}]

TOOLS = {"check_stock": check_stock}

messages = [{"role": "user", "content": "Do we have amoxicillin 500mg?"}]

resp = completion(model=MODEL, messages=messages, tools=TOOL_SCHEMAS)
msg = resp.choices[0].message
messages.append(msg.model_dump())

# Run any tool calls the model made
for tc in msg.tool_calls or []:
    args = json.loads(tc.function.arguments)
    result = TOOLS[tc.function.name](**args)
    messages.append({
        "role": "tool",
        "tool_call_id": tc.id,
        "content": json.dumps(result),
    })

# Get the model's final answer
resp = completion(model=MODEL, messages=messages, tools=TOOL_SCHEMAS)
print("=== Final Answer ===")
print(resp.choices[0].message.content)
