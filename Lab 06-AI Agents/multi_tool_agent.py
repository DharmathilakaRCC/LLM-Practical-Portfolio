import ast
import datetime
import operator
import platform
import subprocess
import time
from pathlib import Path

import psutil
import pyautogui
import pygetwindow as gw
from langchain.messages import HumanMessage, SystemMessage, ToolMessage
from langchain.tools import tool
from langchain_ollama import ChatOllama


ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def safe_calculate(expression: str) -> float:
    """Safely evaluate a basic mathematical expression."""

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
    """Perform a mathematical calculation and show it in Windows Calculator."""
    result = safe_calculate(expression)

    subprocess.Popen("calc.exe")
    time.sleep(2)

    windows = gw.getWindowsWithTitle("Calculator")
    if windows:
        windows[0].activate()
        time.sleep(1)

    pyautogui.write(expression, interval=0.1)
    pyautogui.press("enter")

    return f"{expression} = {result}"


@tool
def date_and_time() -> str:
    """Get the current date and time."""
    return datetime.datetime.now().strftime("%A, %d %B %Y, %I:%M %p")


@tool
def open_notepad(text: str) -> str:
    """Open Notepad and write the supplied text."""
    subprocess.Popen("notepad.exe")
    time.sleep(2)
    pyautogui.write(text, interval=0.1)

    return f"Opened Notepad and wrote: {text}"


@tool
def file_search(directory: str, extension: str = ".pdf") -> str:
    """Find files with a given extension inside a directory."""
    folder = Path(directory)

    if not folder.exists():
        return f"Directory not found: {directory}"

    files = [str(file) for file in folder.rglob(f"*{extension}")]

    if not files:
        return f"No {extension} files found in {directory}"

    return "\n".join(files)


@tool
def create_file(file_path: str, content: str) -> str:
    """Create a text file with the supplied content."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

    return f"Created file: {path}"


@tool
def system_information() -> str:
    """Get operating system, processor, memory, and CPU information."""
    memory = psutil.virtual_memory()

    return (
        f"Operating system: {platform.system()} {platform.release()}\n"
        f"Processor: {platform.processor()}\n"
        f"CPU cores: {psutil.cpu_count(logical=True)}\n"
        f"Total memory: {memory.total / (1024 ** 3):.2f} GB\n"
        f"Available memory: {memory.available / (1024 ** 3):.2f} GB"
    )


tools = [
    calculator,
    date_and_time,
    open_notepad,
    file_search,
    create_file,
    system_information,
]

tool_map = {tool.name: tool for tool in tools}

llm = ChatOllama(model="llama3.2:3b", temperature=0)
llm_with_tools = llm.bind_tools(tools)


def normalize_tool_args(raw_args: dict) -> dict:
    """Handle nested arguments returned by some Ollama tool calls."""
    for key in ("parameters", "arguments"):
        if key in raw_args and isinstance(raw_args[key], dict):
            return raw_args[key]

    return raw_args


def run_agent(user_query: str) -> None:
    messages = [
        SystemMessage(
            content=(
                "You are a Windows desktop assistant. "
                "Use the available tools whenever they match the user's request. "
                "For calculations, always use the calculator tool."
            )
        ),
        HumanMessage(content=user_query),
    ]

    response = llm_with_tools.invoke(messages)
    print("\nModel tool calls:", response.tool_calls)
    messages.append(response)

    if not response.tool_calls:
        print("Agent:", response.content)
        return

    for tool_call in response.tool_calls:
        tool_args = normalize_tool_args(tool_call["args"])
        tool_result = tool_map[tool_call["name"]].invoke(tool_args)

        print("\nTool result:\n", tool_result)

        messages.append(
            ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"],
            )
        )

    final_response = llm.invoke(messages)
    print("\nAgent:", final_response.content)


if __name__ == "__main__":
    print("MULTI-TOOL AI AGENT")
    print("Type 'exit' to close the program.")

    while True:
        query = input("\nYou: ")

        if query.lower() == "exit":
            break

        run_agent(query)