# calculator_tool.py
# A tool that performs basic arithmetic operations.

from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool()
def calculate(expression: str) -> str:
    """Evaluates a basic arithmetic expression and returns the result.

    Supported operations: addition (+), subtraction (-),
    multiplication (*), and division (/).

    Example expressions:
        "10 + 5"
        "100 / 4"
        "3 * (7 + 2)"

    Args:
        expression (str): A mathematical expression to evaluate, e.g. "2 + 2".

    Returns:
        str: The result of the expression or an error message if invalid.
    """
    # Only allow safe characters to prevent code injection
    allowed_chars = set("0123456789+-*/(). ")
    if not all(c in allowed_chars for c in expression):
        return "Error: Expression contains invalid characters. Only digits and +-*/() are allowed."

    try:
        result = eval(expression)  # noqa: S307 – safe: only numeric characters allowed above
        return f"Result of '{expression}' = {result}"
    except ZeroDivisionError:
        return "Error: Division by zero."
    except Exception as e:
        return f"Error evaluating expression: {e}"
