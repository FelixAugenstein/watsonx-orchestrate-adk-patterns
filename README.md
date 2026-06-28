# watsonx Orchestrate ADK Patterns

A collection of reference patterns, examples, and templates for building agents,
tools, knowledge bases, and connections with the
[watsonx Orchestrate Agent Developer Kit (ADK)](https://developer.watson-orchestrate.ibm.com/).

---

## Repository Structure

```
watsonx-orchestrate-adk-patterns/
├── agents/               # Agent definition YAML files
├── tools/                # Python tool implementations
├── knowledge_bases/      # Knowledge base definitions and source documents
├── connections/          # Connection definition YAML files
├── prompts/              # Prompt templates (e.g. for IBM Bob coding assistant)
└── README.md
```

---

## Agents

Agent definitions live in the [`agents/`](agents/) folder as YAML files that
follow the `spec_version: v1` schema.

### Key fields

| Field | Description |
|---|---|
| `name` | Unique identifier for the agent |
| `llm` | Model reference in `<provider>/<model-id>` format, e.g. `watsonx/ibm/granite-3-8b-instruct` |
| `style` | Agent reasoning style (`default`, `react`, etc.) |
| `hide_reasoning` | Whether to hide chain-of-thought from the end user |
| `memory_enabled` | Persist conversation memory across sessions |
| `description` | Short description shown when used as a collaborator |
| `instructions` | System-level behaviour instructions for the agent |
| `collaborators` | List of other agent names this agent can delegate to |
| `tools` | List of tool names available to this agent |
| `knowledge_base` | List of knowledge base names the agent can retrieve from |
| `restrictions` | `editable` or `locked` |
| `is_schedulable` | Allow the agent to be triggered on a schedule |
| `icon` | Inline SVG icon string |

### Example

See [`agents/example_agent.yaml`](agents/example_agent.yaml) for a fully
annotated starter template.

---

## Tools

Python tools live in the [`tools/`](tools/) folder. Each tool is a Python
function decorated with `@tool()` from the ADK.

### Included examples

| File | What it demonstrates |
|---|---|
| [`hello_tool.py`](tools/hello_tool.py) | Minimal tool — greets a user by name |
| [`calculator_tool.py`](tools/calculator_tool.py) | Arithmetic evaluation with input sanitisation |
| [`api_call_tool.py`](tools/api_call_tool.py) | HTTP GET request to a public REST API (Open-Meteo weather) |
| [`database_query_tool.py`](tools/database_query_tool.py) | SQLite SELECT query — illustrates DB access patterns |
| [`data_transform_tool.py`](tools/data_transform_tool.py) | Parses CSV rows and maps them to named headers |

### Tool skeleton

```python
from ibm_watsonx_orchestrate.agent_builder.tools import tool

@tool()
def my_tool(input: str) -> str:
    """One-line summary of what this tool does.

    Args:
        input (str): Description of the input parameter.

    Returns:
        str: Description of what the tool returns.
    """
    return f"Result: {input}"
```

> **Tip:** The docstring is critical — the agent uses it to decide when and how
> to call the tool. Always write a clear, accurate docstring.

---

## Connections

Connection definitions live in the [`connections/`](connections/) folder.

Connections allow tools to access external services (APIs, databases, etc.)
without embedding credentials directly in tool code. In watsonx Orchestrate,
a connection bundles the endpoint, authentication type, and — via the secrets
manager — the actual credentials.

### Supported authentication types

| Type | When to use |
|---|---|
| `api_key` | REST APIs protected by a single API key or Bearer token |
| `basic` | Services using HTTP Basic Auth (username + password) |
| `oauth2` | Services that issue short-lived OAuth 2.0 access tokens |
| `none` | Public APIs that require no authentication |

### Using a connection inside a tool

```python
from ibm_watsonx_orchestrate.agent_builder.connections import get_connection

@tool()
def call_my_api(query: str) -> str:
    """Calls a secured REST API using a managed connection."""
    conn = get_connection("my_api_connection")   # name matches connection YAML
    headers = {"Authorization": f"Bearer {conn.api_key}"}
    # … make HTTP request using conn.base_url + headers …
```

See [`connections/example_api_connection.yaml`](connections/example_api_connection.yaml)
for a fully annotated connection template.

---

## Knowledge Bases

Knowledge base source documents and configuration belong in the
[`knowledge_bases/`](knowledge_bases/) folder.

A knowledge base can be backed by:
- PDF, DOCX, or TXT documents
- Web URLs (crawled at ingestion time)
- IBM Watson Discovery collections

Attach a knowledge base to an agent via the `knowledge_base` list in the agent
YAML. The agent will use retrieval-augmented generation (RAG) to answer
questions from the ingested content.

---

## Remote MCP Toolkits

Remote MCP integration connects watsonx Orchestrate to tools hosted on external servers — cloud services, third-party APIs, or any infrastructure outside your local environment. Toolkits are managed via the ADK CLI.

### Add a remote MCP toolkit

```bash
orchestrate toolkits add --kind mcp --name <name> --description "<description>" \
  --url <server-url> --transport <sse|streamable_http> --tools <tool-name>
```

**Example — CoinGecko via SSE:**

```bash
orchestrate toolkits add --kind mcp --name coingecko --description "coingecko toolkit" \
  --url "https://mcp.api.coingecko.com/sse" --transport "sse" \
  --tools "get_range_coins_market_chart"
```

### Import from a YAML file

Useful for CI/CD pipelines and repeatable deployments:

```yaml
# toolkit_name.yaml
spec_version: v1
kind: mcp
name: toolkit_name
transport: streamable_http   # streamable_http | sse
server_url: http://my-mcp-server/mcp
tools:
  - *
connections:
  - my_connection
```

```bash
orchestrate toolkits import -f toolkit_name.yaml -a my_connection
```

### Supported protocols & auth

| Protocol | Notes |
|---|---|
| `sse` | Server-Sent Events; 30-second handshake timeout |
| `streamable_http` | Streamable HTTP; same 30-second timeout |

Supported authentication: OAuth2, API Key, Bearer Token, Basic Auth, Key-Value.
When using an API key with a custom header name, use the Key-Value method.

### When to use remote MCP

- Tools must run on external infrastructure or cloud services
- You need centralised tool management across multiple Orchestrate instances
- Tools require specialised infrastructure not available inside Orchestrate

> **Trade-off:** remote MCP adds ~50–200 ms of network latency per tool call compared to local Python tools or local MCP toolkits.

---

## Prompts

The [`prompts/`](prompts/) folder contains ready-to-use prompt templates for
**Bob**, IBM's AI coding assistant built into the ADK and developer tooling.

### Available prompts

| File | Purpose |
|---|---|
| [`bob_import_car_manual_agent.md`](prompts/bob_import_car_manual_agent.md) | Ask Bob to import an agent + knowledge base for a car-manual customer-support use case |

#### How to use a Bob prompt

1. Open Bob inside your IDE or at [IBM Developer](https://developer.ibm.com/).
2. Copy the prompt text from the `.md` file.
3. Paste it into the Bob chat window.
4. Bob will follow the steps described in the prompt — creating, configuring,
   and linking the agent and knowledge base in your target environment.

---

## Getting Started

### Prerequisites

- Python 3.10+
- watsonx Orchestrate ADK: `pip install ibm-watsonx-orchestrate`
- An active IBM Cloud account with watsonx Orchestrate provisioned

### Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install ibm-watsonx-orchestrate
```

### Authenticate

```bash
export WATSONX_ORCHESTRATE_API_KEY=<your-api-key>
export WATSONX_ORCHESTRATE_URL=<your-instance-url>
```

### Deploy an agent

```bash
orchestrate agents deploy --file agents/example_agent.yaml
```

### Deploy a tool

```bash
orchestrate tools deploy --file tools/calculator_tool.py
```

---

## Contributing

1. Fork this repository.
2. Create a feature branch: `git checkout -b feat/my-pattern`.
3. Add your agent/tool/prompt under the appropriate folder.
4. Submit a pull request with a short description of the pattern.

---

## License

This project is licensed under the [Apache 2.0 License](LICENSE).
