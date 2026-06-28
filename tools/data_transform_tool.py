# data_transform_tool.py
# A tool that transforms a comma-separated string into a formatted summary.
# Demonstrates working with structured text data inside a tool.

from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool()
def summarise_csv_row(csv_row: str, headers: str) -> str:
    """Parses a comma-separated row of values and maps it to named columns,
    returning a human-readable summary.

    Example:
        csv_row  = "Alice,30,Engineer"
        headers  = "Name,Age,Role"
        → "Name: Alice | Age: 30 | Role: Engineer"

    Args:
        csv_row (str): Comma-separated values, e.g. "Alice,30,Engineer".
        headers (str): Comma-separated column headers in the same order, e.g. "Name,Age,Role".

    Returns:
        str: A formatted key-value summary of the row, or an error message.
    """
    values = [v.strip() for v in csv_row.split(",")]
    keys = [k.strip() for k in headers.split(",")]

    if len(values) != len(keys):
        return (
            f"Error: number of values ({len(values)}) does not match "
            f"number of headers ({len(keys)})."
        )

    pairs = " | ".join(f"{k}: {v}" for k, v in zip(keys, values))
    return pairs
