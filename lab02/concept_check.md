# Lab 2: Architectures: A ReAct Agent From Scratch: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Classify a thermostat, a chess engine and a ReAct agent as reactive, deliberative or hybrid, with one reason each.

Thermostat: Reactive. It uses a simple condition-action rule — if the temperature is below the target, turn the heater on. It has no memory and does no planning.

Chess engine: Deliberative. It maintains an internal model of the board and searches through possible future moves before choosing one. It plans ahead rather than reacting instantly.

ReAct agent: Hybrid. It is reactive because each step responds to the latest Observation, and it is deliberative because the Thought lines let it plan across multiple steps before acting.




## Q2. In the trace above, which lines are percepts, and which are actions?

The percepts are the initial Question: and every Observation: line. These are what the agent receives from its environment (the user and the tool results).

The actions are the Action: and Action Input: lines. These are what the agent outputs to affect the environment (by calling a tool).


## Q3. Why do we pass `stop=["Observation:"]` when calling the model?

We pass stop=["Observation:"] so that the model stops generating text immediately after it writes the Action Input. If we didn't stop it, the model would hallucinate its own fake Observation (inventing the tool's result) instead of waiting for the real Python code to run the tool and return the actual answer. This keeps the loop honest: only the code computes, never the model.


## Q4. Map the trace above to the BDI terms belief, desire and intention.

Belief: The Observation: lines. These are the facts the agent now holds to be true about the world (e.g., "Observation: 1025" — it now believes the total cost is 1025).

Desire: The original Question:. This is the goal the agent wants to achieve (e.g., "How much will I have left?").

Intention: The Action: and Action Input: lines. This is the specific step the agent is committed to executing right now to move toward its desire (e.g., "Action: calculator" — it intends to compute).



