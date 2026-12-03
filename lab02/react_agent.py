import os
import re
from dotenv import load_dotenv
from litellm import completion
from tools import AVAILABLE_TOOLS

load_dotenv(override=True)
MODEL = os.getenv("LLM_MODEL")

SYSTEM_PROMPT = """You are a ReAct agent helping a trader at Makola Market.

You have access to the following tools:
1. calculator: Use this for arithmetic. Input is a math expression (e.g., "4*185 + 3*95").
2. wiki_lookup: Use this to look up facts. Input is a Wikipedia page title (e.g., "Bono East Region").
3. finish: Use this when you have the final answer. Input is the final answer text.

You must use EXACTLY this format on every step:
Thought: <your reasoning>
Action: calculator | wiki_lookup | finish
Action Input: <input for the tool, or the final answer if finish>

Begin!
"""

ACTION_RE = re.compile(r"Action:\s*(\w+)\s*\nAction Input:\s*(.*)", re.DOTALL)

def parse(text):
    m = ACTION_RE.search(text)
    if not m:
        return None, None
    return m.group(1).strip(), m.group(2).strip()

def run_agent(question: str, max_steps=6, trace_file=None):
    print(f"\n=== Starting ReAct Agent ===")
    print(f"Question: {question}\n")

    trace_lines = [f"Question: {question}\n"]
    transcript = f"{SYSTEM_PROMPT}\nQuestion: {question}\n"

    for step in range(max_steps):
        current_prompt = transcript + "Thought:"

        response = completion(
            model="gemini/gemini-3.5-flash-lite",
            messages=[{"role": "user", "content": current_prompt}],
            stop=["Observation:"]
        )
        llm_output = response.choices[0].message.content.strip()

        transcript += f"Thought: {llm_output}\n"
        print(f"[Step {step+1}]")
        print(f"Thought: {llm_output}")
        trace_lines.append(f"Thought: {llm_output}\n")

        action, action_input = parse(llm_output)

        if not action:
            print("❌ Error: Could not parse Action.")
            correction = "Observation: ERROR: Invalid format. Please output 'Action:' and 'Action Input:'.\n"
            transcript += correction
            trace_lines.append(correction)
            continue

        if action == "finish":
            print(f"\n✅ [Final Answer]: {action_input}")
            trace_lines.append(f"Action: finish\nAction Input: {action_input}\n\n✅ Final Answer: {action_input}\n")
            if trace_file:
                with open(trace_file, "w") as f:
                    f.writelines(trace_lines)
                print(f"💾 Trace saved to {trace_file}")
            return action_input

        if action in AVAILABLE_TOOLS:
            print(f"🛠️  Action: {action}")
            print(f"📥 Action Input: {action_input}")
            observation = AVAILABLE_TOOLS[action](action_input)
            print(f"👁️  Observation: {observation}\n")
            transcript += f"Observation: {observation}\n"
            trace_lines.append(f"Action: {action}\nAction Input: {action_input}\nObservation: {observation}\n")
        else:
            print(f"❌ Unknown tool: {action}")
            error_obs = f"Observation: ERROR: Unknown tool '{action}'. Use calculator, wiki_lookup, or finish.\n"
            transcript += error_obs
            trace_lines.append(error_obs)

    print("\n❌ [Error]: Reached maximum steps without a final answer.")
    trace_lines.append("❌ Error: Max steps reached.\n")
    if trace_file:
        with open(trace_file, "w") as f:
            f.writelines(trace_lines)
        print(f"💾 Trace saved to {trace_file}")
    return "Error: Max steps reached."

if __name__ == "__main__":
    question = "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?"
    run_agent(question, trace_file="evidence/trace_1.txt")