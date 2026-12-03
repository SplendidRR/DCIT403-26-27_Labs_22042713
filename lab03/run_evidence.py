import asyncio
import json
import time
from datetime import datetime
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from litellm import acompletion

load_dotenv(override=True)
MODEL = "gemini/gemini-3.5-flash-lite" 
params = StdioServerParameters(command="python", args=["server.py"])

# The 6 questions the manual asks for
QUESTIONS = [
    "Do we have amoxicillin 500mg?",
    "Which items expire within 60 days?",
    "How much does Paracetamol syrup cost?",
    "What is the cheapest version of Amoxicillin?",
    "Record a sale of 2 packs of Amoxicillin 500mg.",
    "Record a sale of 100 packs of Amoxicillin 500mg." # Oversale attempt
]

async def main():
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            tools = (await session.list_tools()).tools
            schemas = [{"type": "function", "function": {
                "name": t.name, "description": t.description, "parameters": t.inputSchema
            }} for t in tools]

            # Clear the log file
            log_file = "evidence/tool_calls.jsonl"
            open(log_file, "w").close()

            for question in QUESTIONS:
                print(f"\n=============================================")
                print(f"QUESTION: {question}")
                print(f"=============================================")
                
                messages = [{"role": "user", "content": question}]
                
                while True:
                    resp = await acompletion(model=MODEL, messages=messages, tools=schemas)
                    msg = resp.choices[0].message
                    messages.append(msg.model_dump(exclude_none=True))
                    
                    if not msg.tool_calls:
                        print(f"\n🤖 Final Answer: {msg.content}")
                        break
                    
                    for tc in msg.tool_calls:
                        name = tc.function.name
                        args = json.loads(tc.function.arguments)
                        print(f"\n🛠️  Tool: {name} | Args: {args}")
                        
                        start_time = time.time()
                        result = await session.call_tool(name, args)
                        duration_ms = int((time.time() - start_time) * 1000)
                        
                        tool_output = result.content[0].text if result.content else "{}"
                        print(f"👁️  Result (took {duration_ms}ms): {tool_output[:150]}...")
                        
                        # Log to JSONL
                        log_entry = {
                            "timestamp": datetime.now().isoformat(),
                            "tool": name,
                            "arguments": args,
                            "summary": tool_output[:100],
                            "duration_ms": duration_ms
                        }
                        with open(log_file, "a") as f:
                            f.write(json.dumps(log_entry) + "\n")
                            
                        messages.append({
                            "role": "tool",
                            "tool_call_id": tc.id,
                            "name": name,
                            "content": tool_output
                        })

if __name__ == "__main__":
    asyncio.run(main())
