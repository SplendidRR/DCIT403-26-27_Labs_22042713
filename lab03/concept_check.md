# Lab 3: Percepts and Actions as Tools: Function Calling and MCP: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. List one advantage and one disadvantage of native function calling compared with the Lab 2 text protocol.

Advantage: It is much more robust. The API enforces the JSON schema, so you don't have to write complex regex parsers, and the model rarely makes formatting mistakes.

Disadvantage: It relies on the model API supporting native tool calling (some open-source/local models don't), and you have less control over the exact prompt format compared to a simple text loop.




## Q2. In MCP, what is the difference between a tool and a resource? Give a pharmacy example of each.

Tool: An executable function the model can call to perform an action or calculation. (Pharmacy example: record_sale to deduct stock).

Resource: A read-only piece of data the model can read into its context. (Pharmacy example: The raw pharmacy_stock.csv file exposed as a resource).


## Q3. Why should `record_sale` check the quantity even though the system prompt already says "never oversell"?

Because the model can hallucinate or make mistakes. The system prompt is just a suggestion to the LLM; it is not a hard constraint. The Python code is the actual enforcer. If the code doesn't check the quantity, a confused model could sell stock that doesn't exist.


## Q4. Which messages in the worked example are percepts?

Message 3 (the tool: message returning the JSON data) is the percept. It is the new information the agent receives from its environment (the pharmacy database).
