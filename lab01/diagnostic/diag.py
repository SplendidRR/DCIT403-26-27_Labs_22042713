import os
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")

# Check if LLM_MODEL is set
if not MODEL:
    print("ERROR: LLM_MODEL is not set. Please check your .env file or environment variables.")
    raise SystemExit(1)

here = Path(__file__).parent
questions = here.joinpath("questions.txt").read_text().splitlines()

lines = []
total = 0

print("Running diagnostic...")
for q in questions:
    r = completion(model=MODEL, messages=[{"role": "user", "content": q}], temperature=0)
    answer = r.choices[0].message.content
    tokens = r.usage.total_tokens
    total += tokens
    lines.append(f"### {q}\n{answer}\n\nTokens used: {tokens}\n")
    print(f"Answered: {q}")

# Write to answers.md
output = "# Diagnostic Answers\n\n" + "\n".join(lines) + f"\n**Total tokens used across all questions:** {total}\n"
here.joinpath("answers.md").write_text(output)
print("Done! Wrote answers.md")
