import os
from litellm import completion
from dotenv import load_dotenv

load_dotenv(override=True)
MODEL = "groq/openai/gpt-oss-20b" # Using Groq for the baseline test

questions = [
    "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?",
    "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?",
    "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?",
    "What is the capital of the Bono East Region?",
    "Who is the current Minister for Education in Ghana?"
]

lines = ["# Baseline: Model on its own (No Tools)\n"]
for i, q in enumerate(questions, 1):
    print(f"Asking Q{i}...")
    r = completion(model=MODEL, messages=[{"role": "user", "content": q}], temperature=0.7, tool_choice="none")
    ans = r.choices[0].message.content.strip()
    lines.append(f"### Q{i}: {q}\n**Answer:** {ans}\n")

with open("evidence/baseline.md", "w") as f:
    f.writelines(lines)
print("Saved to evidence/baseline.md")
