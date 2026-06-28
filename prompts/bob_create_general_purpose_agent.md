# Create a General-Purpose Assistant Agent

Create and deploy a general-purpose conversational agent in watsonx Orchestrate from scratch. This prompt is a good starting point whenever you want a clean, configurable agent without any specialised tools or knowledge bases attached yet.

---

```
Please create a new watsonx Orchestrate agent using the IBM Cloud EU-DE environment.

The agent should be a general-purpose assistant with the following properties:
- Name: general_assistant
- Model: watsonx/ibm/granite-3-8b-instruct
- Style: default
- Description: A helpful general-purpose assistant that can answer questions, summarise text, and help users with everyday tasks.
- Instructions: You are a friendly and helpful assistant. Answer questions clearly and concisely. If you are unsure about something, say so rather than guessing.
- Set hide_reasoning to false so reasoning steps are visible during development.
- Set memory_enabled to false for now.
- Set is_schedulable to false.
- Add a welcoming start message that briefly introduces the assistant.
- Add the following starter prompts:
  - "What can you help me with?"
  - "Summarise this text for me"
  - "Help me draft an email"

Use the example YAML files in this repository as reference for the agent definition format. Once the agent is created, verify it is available and responsive in the watsonx Orchestrate environment.
```
