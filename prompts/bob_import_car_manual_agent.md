# Import a Car Manual Support Agent with a Knowledge Base

Import an agent that answers questions about a specific car model using a PDF car manual as its knowledge base. The agent should only use information from that document and always respond in the language of the knowledge base.

---

```
Please use the IBM Cloud EU-DE environment and import an agent together with a knowledge base for that agent.

Use the car-manufacturer-support-agent.yaml file located under @/car-manufacturer-customer-support/agents as the agent definition.

As the knowledge base, use the PDF file found in @/car-manufacturer-customer-support/knowledge_base/.

When setting up the agent:
- Create a welcoming start message that introduces the assistant and tells the user what they can ask about (e.g. vehicle features, maintenance, and FAQs from the car manual).
- Add the following starter prompts so users can quickly explore:
  - "Schnellstart und Tipps"
  - "Auf einen Blick"
  - "Wartung und Service"
  - "Häufige Fragen"

Important behaviour rules for the agent:
- The agent must always respond in German, because the knowledge base is written in German.
- The agent must only use information from the knowledge base and must not fall back on general LLM knowledge.
- Use the example YAML files in this repository as reference for the agent definition and knowledge base configuration.

If any import or ingestion errors occur, especially for the knowledge base, you can ignore them. Simply verify afterwards that the knowledge base is listed as available in the watsonx Orchestrate environment and is linked to the agent.
```
