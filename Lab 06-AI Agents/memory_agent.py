import ast
import operator
import re
import sqlite3
from pathlib import Path

from langchain.messages import HumanMessage, SystemMessage, ToolMessage
from langchain.tools import tool
from langchain_ollama import ChatOllama


DATABASE_FILE = Path("agent_memory.db")

ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def setup_database() -> None:
    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                information TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def save_memory(category: str, information: str) -> None:
    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.execute(
            "INSERT INTO memories (category, information) VALUES (?, ?)",
            (category, information),
        )


def detect_and_save_memory(user_input: str) -> str:
    """Save useful personal facts stated by the user."""
    name_match = re.search(r"\bmy name is\s+([A-Za-z]+)", user_input, re.IGNORECASE)

    if name_match:
        name = name_match.group(1)
        information = f"The user's name is {name}."
        save_memory("name", information)
        return f"Saved memory: {information}"

    if user_input.lower().startswith("i like "):
        information = user_input.strip()
        save_memory("preference", information)
        return f"Saved memory: {information}"

    if user_input.lower().startswith("i am studying "):
        information = user_input.strip()
        save_memory("study", information)
        return f"Saved memory: {information}"

    return "No new information to save."


def safe_calculate(expression: str) -> float:
    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[type(node.op)](
                evaluate(node.left),
                evaluate(node.right),
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_OPERATORS:
            return ALLOWED_OPERATORS[type(node.op)](evaluate(node.operand))

        raise ValueError("Only basic mathematical expressions are allowed.")

    return evaluate(ast.parse(expression, mode="eval"))


@tool
def calculator(expression: str) -> str:
    """Perform a basic mathematical calculation."""
    return f"{expression} = {safe_calculate(expression)}"


@tool
def search_student_info(query: str) -> str:
    """Search saved information about the user from the SQLite memory database."""
    with sqlite3.connect(DATABASE_FILE) as connection:
        rows = connection.execute(
            """
            SELECT category, information, created_at
            FROM memories
            WHERE LOWER(information) LIKE LOWER(?)
               OR LOWER(category) LIKE LOWER(?)
            ORDER BY id DESC
            """,
            (f"%{query}%", f"%{query}%"),
        ).fetchall()

    if not rows:
        return "No matching memories found."

    return "\n".join(
        f"[{category}] {information} ({created_at})"
        for category, information, created_at in rows
    )


tools = [calculator, search_student_info]
tool_map = {tool.name: tool for tool in tools}

llm = ChatOllama(model="llama3.2:3b", temperature=0)
llm_with_tools = llm.bind_tools(tools)


def normalize_tool_args(raw_args: dict) -> dict:
    for key in ("parameters", "arguments"):
        if key in raw_args and isinstance(raw_args[key], dict):
            return raw_args[key]
    return raw_args


def run_agent(user_query: str) -> None:
    memory_status = detect_and_save_memory(user_query)
    print(f"\n[MEMORY] {memory_status}")

    lower_query = user_query.lower()

    if "my name" in lower_query or "remember" in lower_query:
        memory_result = search_student_info.invoke({"query": "name"})
        print(f"\n[MEMORY SEARCH RESULT]\n{memory_result}")
        return

    messages = [
        SystemMessage(
            content=(
                "You are an intelligent student AI agent. "
                "Use calculator for mathematics. "
                "Use search_student_info for questions about previously saved user information."
            )
        ),
        HumanMessage(content=user_query),
    ]

    response = llm_with_tools.invoke(messages)
    print(f"\n[TOOL SELECTED] {response.tool_calls}")
    messages.append(response)

    if not response.tool_calls:
        print(f"\nAgent: {response.content}")
        return

    for tool_call in response.tool_calls:
        tool_args = normalize_tool_args(tool_call["args"])
        tool_result = tool_map[tool_call["name"]].invoke(tool_args)

        print(f"\n[TOOL RESULT]\n{tool_result}")

        messages.append(
            ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"],
            )
        )

    final_response = llm.invoke(messages)
    print(f"\nAgent: {final_response.content}")


if __name__ == "__main__":
    setup_database()

    print("=" * 45)
    print("INTELLIGENT STUDENT AI AGENT")
    print("SHORT-TERM MEMORY + SQLITE MEMORY")
    print("=" * 45)
    print("Type 'exit' to close the program.")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        run_agent(user_input)