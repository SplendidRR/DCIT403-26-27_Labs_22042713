# PEAS Analysis: Campus Info Bot

## PEAS Table

| Component | Description |
| :--- | :--- |
| **Performance Measure** | Answers must be accurate, grounded in the provided facts, and concise. The bot must admit when it does not know the answer and point the user to the department office. |
| **Environment** | A terminal chat window. The environment includes the user's typed questions and a static text file of 6-8 fictional campus office facts. |
| **Actuators** | The bot can only output text to the terminal. It cannot register, book, change, or perform any real-world action. |
| **Sensors** | The bot reads the user's typed input (and previous conversation history) and loads the facts file at startup. |

## Environment Classification

| Property | Classification | Justification |
| :--- | :--- | :--- |
| **Observability** | Partially observable | The bot only "sees" the text the user types and the facts file, not the actual physical campus or the user's real identity. |
| **Determinism** | Stochastic | The user can ask questions in infinite ways, and the LLM's output has inherent randomness (as observed in the temperature tests). |
| **Episodic / Sequential** | Sequential | The bot keeps a history of the conversation, so what the user asked in turn 1 affects how the bot answers in turn 5. |
| **Static / Dynamic** | Static | The facts file does not change while the bot is running. The environment only changes when the user types a new message. |
| **Discrete / Continuous** | Discrete | The interaction is turn-based text. There are no continuous real-time signals (like a self-driving car would have). |
| **Agents** | Single-agent | The bot operates alone to answer the user. There are no other agents acting in the environment. |
