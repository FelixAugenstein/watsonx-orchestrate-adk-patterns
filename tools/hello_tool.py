# hello_tool.py
# A minimal example tool that greets a user by name.

from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool()
def greet_user(input: str) -> str:
    """Greets the user with a personalised message.

    Args:
        input (str): The name of the person to greet.

    Returns:
        str: A greeting message.
    """
    return f"Hello, {input}! Welcome to watsonx Orchestrate."
