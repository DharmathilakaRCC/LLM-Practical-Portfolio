import ast
import operator
import subprocess
import time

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

    tree = ast.parse(expression, mode="eval")
    return evaluate(tree)


@tool
def calculator(expression: str) -> str:
    """Calculate a basic mathematical expression using Windows Calculator."""
    result = safe_calculate(expression)

    subprocess.Popen("calc.exe")
    time.sleep(2)

    calculator_windows = gw.getWindowsWithTitle("Calculator")
    if calculator_windows:
        calculator_windows[0].activate()
        time.sleep(1)

    pyautogui.write(expression, interval=0.1)
    pyautogui.press("enter")

    return f"{expression} = {result}"


llm = ChatOllama(model="llama3.2:3b", temperature=0)
llm_with_tools = llm.bind_tools([calculator])


def run_agent(user_request: str) -> None:
    messages = [
        SystemMessage(
            content=(
                "You are a calculator agent. "
                "Always use the calculator tool for mathematics. "
                "Never calculate mentally when the calculator tool is available."
            )
        ),
        HumanMessage(content=user_request),
    ]

    response = llm_with_tools.invoke(messages)

    print("Model response:", response.content)
    print("Model tool calls:", response.tool_calls)

    messages.append(response)

    if not response.tool_calls:
        print("The model did not select a tool. Try running the program again.")
        return

    for tool_call in response.tool_calls:
        result = calculator.invoke(tool_call["args"])
        print("Tool result:", result)

        messages.append(
            ToolMessage(
                content=result,
                tool_call_id=tool_call["id"],
            )
        )

    final_response = llm.invoke(messages)
    print("Agent:", final_response.content)


if __name__ == "__main__":
    run_agent(
        "You MUST call the calculator tool now. Do not calculate mentally. "
        "Use expression: (25 * 8) + 12."
    )