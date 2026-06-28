# Create an Agent with a Custom Python Tool and Import Both

Create a Python tool, wire it into an agent definition, and import both into watsonx Orchestrate in one go. Use this prompt when you want Bob to generate tool code and the matching agent YAML, then deploy everything to your environment.

---

```
Please create a Python tool and a matching watsonx Orchestrate agent, then import both into the IBM Cloud EU-DE environment.

Tool requirements:
- The tool should be called get_current_weather.
- It should accept a city name as a string input and return a short weather summary for that city by calling a public weather API (no API key required, e.g. Open-Meteo combined with a geocoding step).
- Use the @tool() decorator from ibm_watsonx_orchestrate.agent_builder.tools.
- Include a clear docstring that describes the input, output, and what the tool does — the agent relies on this to decide when to call the tool.
- Follow the style of the example tools in the tools/ folder of this repository.

Agent requirements:
- Name: weather_assistant
- Model: watsonx/ibm/granite-3-8b-instruct
- Description: An assistant that answers questions about current weather conditions for any city.
- Instructions: You are a weather assistant. When the user asks about the weather in a city, always use the get_current_weather tool to retrieve up-to-date information. Do not guess or use general knowledge for weather data.
- Attach the get_current_weather tool to the agent.
- Add a welcoming start message and the following starter prompts:
  - "What is the weather in Berlin?"
  - "Is it raining in Tokyo right now?"
  - "What temperature is it in New York?"

Use the example YAML and tool files in this repository as reference. After importing, verify that the tool is registered and the agent is available in the watsonx Orchestrate environment.
```
