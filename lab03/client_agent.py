import asyncio
import json
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from litellm import acompletion

load_dotenv(override=True)
# We use Gemini because Groq's model has issues with tool calling in LiteLLM
MODEL = "gemini/gemini-3.5-flash-lite" 

params = StdioServerParameters(command="python", args=["server.py"])

async def main():
    # 1. Start the MCP server over stdio
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # 2. Discover tools
            tools = (await session.list_tools()).tools
            schemas = [{"type": "function", "function": {
                "name": t.name, 
                "description": t.description,
                "parameters": t.inputSchema
            }} for t in tools]
            
            print(f"✅ Connected to MCP Server. Found {len(schemas)} tools:")
            for s in schemas:
                print(f" - {s['function']['name']}")
            print("\n")

            # 3. The Agent Loop
            question = "Do we have amoxicillin 500mg?"
            messages = [{"role": "user", "content": question}]
            print(f"User: {question}")

            while True:
                # Call the model with the MCP tool schemas
                resp = await acompletion(model=MODEL, messages=messages, tools=schemas)
                msg = resp.choices[0].message
                
                # Add the model's response to the chat history
                messages.append(msg.model_dump(exclude_none=True))
                
                # If the model didn't call a tool, it's done
                if not msg.tool_calls:
                    print(f"\n🤖 Final Answer: {msg.content}")
                    break
                
                # 4. Execute the tool calls via MCP
                for tc in msg.tool_calls:
                    name = tc.function.name
                    args = json.loads(tc.function.arguments)
                    print(f"\n🛠️  Model calling tool: {name}")
                    print(f"📥 Arguments: {args}")
                    
                    # Run tool on the MCP server
                    result = await session.call_tool(name, args)
                    
                    # MCP returns a list of content blocks. We extract the text.
                    tool_output = result.content[0].text if result.content else "{}"
                    print(f"👁️  Observation: {tool_output[:300]}...")
                    
                    # Add the tool result back to the history
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "name": name,
                        "content": tool_output
                    })

if __name__ == "__main__":
    asyncio.run(main())
