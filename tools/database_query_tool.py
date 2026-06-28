# database_query_tool.py
# A tool that queries an SQLite database and returns results as a formatted string.
# Replace the SQLite logic with your database driver (e.g. psycopg2, ibm_db) as needed.
#
# CONNECTIONS NOTE:
# In watsonx Orchestrate, database credentials should be provided via a Connection
# rather than hardcoded. Access the connection details at runtime using:
#
#   from ibm_watsonx_orchestrate.agent_builder.connections import get_connection
#   conn_details = get_connection("my_db_connection")
#   # conn_details contains host, port, username, password, database, etc.
#
# See the connections/ folder in this repository for example connection definitions.

import sqlite3
from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool()
def query_sqlite(db_path: str, query: str) -> str:
    """Executes a read-only SQL SELECT query against a local SQLite database
    and returns the results as a formatted table string.

    Args:
        db_path (str): Path to the SQLite database file, e.g. "./data/sample.db".
        query (str): A SQL SELECT statement to execute, e.g. "SELECT * FROM users LIMIT 5".

    Returns:
        str: Query results formatted as a text table, or an error message.
    """
    if not query.strip().upper().startswith("SELECT"):
        return "Error: Only SELECT statements are permitted."

    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        column_names = [desc[0] for desc in cursor.description]
        connection.close()

        if not rows:
            return "Query executed successfully. No rows returned."

        # Format as a simple text table
        header = " | ".join(column_names)
        separator = "-" * len(header)
        lines = [header, separator] + [" | ".join(str(v) for v in row) for row in rows]
        return "\n".join(lines)

    except sqlite3.Error as e:
        return f"Database error: {e}"
