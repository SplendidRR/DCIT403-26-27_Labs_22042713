import os
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")

# Load the facts from the separate file
FACTS = Path(__file__).with_name("facts.md").read_text()

# Build the system prompt directly from the PEAS analysis
SYSTEM_PROMPT = f"""You are the Campus Info Bot, a helpful terminal assistant for students.

PERFORMANCE MEASURE:
- Answer ONLY using the CAMPUS FACTS below.
- If the question asks you to perform an action (like registering, booking, or changing something), say: "I am a text-only bot and cannot perform actions. Please contact the department office."
- If the answer is not in the facts, say: "I don't have that information. Please contact the department office."
- Keep replies short and clear.

ENVIRONMENT (facts you may use):
{FACTS}

ACTUATORS (limits):
- You can only reply with text.
- You cannot register, book, change, or perform any action.

SENSORS:
- You receive the user's typed messages and the conversation history.
"""

def main():
    # Initialize history with the system prompt
    history = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    print("Campus Info Bot — type 'quit' to exit.")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break
            
        # Add user message to history
        history.append({"role": "user", "content": user_input})
        
        # Send the WHOLE history to the model
        try:
            response = completion(
                model=MODEL,
                messages=history,
                temperature=0
            )
            reply = response.choices[0].message.content
            print(f"Bot: {reply}")
            
            # Add bot reply to history so it remembers for the next turn
            history.append({"role": "assistant", "content": reply})
            
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
