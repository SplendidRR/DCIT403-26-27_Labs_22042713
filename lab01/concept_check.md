# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

Performance Measure: Scan items accurately and quickly, process payments correctly, and prevent theft (weight matching), while keeping the customer satisfied.

Environment: The supermarket checkout lane, the physical items (barcodes, weights), the payment network, and the customer.

Actuators: The scanner laser, the screen display, the speaker (for audio prompts), the receipt printer, and the bagging scale.

Sensors: The barcode scanner, the weight scale (to check bagged items), the touchscreen, the card reader, and the security camera.


## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

It is sequential. The bot needs to remember the history of the conversation. If a user asks "Where is the ICT Helpdesk?" and then follows up with "What time does it open?", the bot must remember the previous turn to know that "it" refers to the ICT Helpdesk. Because the current action depends on previous actions, it is sequential, not episodic.


## Q3. Which part of an LLM agent plays the role of the percept sequence?

The conversation history (the list of previous messages sent to the model) plays the role of the percept sequence. Every time the user types a new message, it is added to this list. When the bot sends the entire list to the LLM, the LLM is processing the complete percept sequence to decide what to do next.

## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

No, it was not irrational. Rationality is about doing the best possible action based on the information the agent has at the time. If the facts block it was given said "Room 204" and the office had physically moved to "Room 300" without the bot being updated, the bot's answer was perfectly rational given its outdated percepts. The fault lies with the environment (the stale facts), not the agent's reasoning.

