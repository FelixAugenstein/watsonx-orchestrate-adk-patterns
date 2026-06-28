# Bob Prompt – Import Agent & Knowledge Base for a Car Manual Support Agent
#
# Use this prompt with Bob (IBM Coding Assistant) to set up a car manufacturer
# customer-support agent backed by a PDF knowledge base inside watsonx Orchestrate.
# Paste the entire block below into a Bob conversation.
#
# ─────────────────────────────────────────────────────────────────────────────

Please use the IBM Cloud EU-DE environment and import an agent together with a
knowledge base for that agent.

Use the `car-manufacturer-support-agent.yaml` file located under
`@/car-manufacturer-customer-support/agents` as the agent definition.

As the knowledge base, use the **compressed** PDF file found in
`@/car-manufacturer-customer-support/knowledge_base/`
(the file whose name ends with `-komprimiert`, so you avoid any file-size issues
during ingestion).

When setting up the agent:
- Create a **welcoming start message** that introduces the assistant and tells
  the user what they can ask about (e.g. vehicle features, maintenance, and FAQs
  from the car manual).
- Add the following **starter prompts** so users can quickly explore:
  - "Schnellstart und Tipps"
  - "Auf einen Blick"
  - "Wartung und Service"
  - "Häufige Fragen"

Important behaviour rules for the agent:
- The agent must **always respond in German**, because the knowledge base is
  written in German.
- The agent must **only use information from the knowledge base** and must not
  fall back on general LLM knowledge.
- Use the provided YAML files in the repository as reference examples for the
  agent definition and knowledge base configuration.

If any import or ingestion errors occur — especially for the knowledge base —
you may ignore them. Simply verify afterwards that the knowledge base is
listed as available in the watsonx Orchestrate environment and is linked to
the agent before considering the task complete.
