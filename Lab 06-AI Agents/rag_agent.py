import ast
import operator
import sqlite3
from pathlib import Path

from langchain.messages import HumanMessage, SystemMessage, ToolMessage
from langchain.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader


DATABASE_FILE = Path("agent_memory.db")
HANDBOOK_FILE = Path("data/handbook.pdf")
vector_store = None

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


def build_vector_store() -> FAISS:
    reader = PdfReader(str(HANDBOOK_FILE))
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""

        if page_text.strip():
            documents.append(
                Document(
                    page_content=page_text,
                    metadata={
                        "source": HANDBOOK_FILE.name,
                        "page": page_number,
                    },
                )
            )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
    )

    chunks = splitter.split_documents(documents)

    embeddings = OllamaEmbeddings(model="qwen3-embedding:0.6b")

    return FAISS.from_documents(chunks, embeddings)


@tool
def calculator(expression: str) -> str:
    """Perform a basic mathematical calculation."""
    return f"{expression} = {safe_calculate(expression)}"


@tool
def search_student_info(query: str) -> str:
    """Search previously saved user information from the SQLite memory database."""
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


@tool
def rag_search(query: str) -> str:
    """Search the university handbook knowledge base for relevant information."""
    if vector_store is None:
        return "The handbook knowledge base is not ready."

    results = vector_store.similarity_search(query, k=3)

    if not results:
        return "No relevant handbook information found."

    formatted_results = []

    for result in results:
        source = result.metadata.get("source", "handbook.pdf")
        page = result.metadata.get("page", "unknown")
        formatted_results.append(
            f"Source: {source}, Page: {page}\n{result.page_content}"
        )

    return "\n\n".join(formatted_results)


tools = [calculator, search_student_info, rag_search]
tool_map = {tool.name: tool for tool in tools}

llm = ChatOllama(model="llama3.2:3b", temperature=0)
llm_with_tools = llm.bind_tools(tools)


def normalize_tool_args(raw_args: dict) -> dict:
    for key in ("parameters", "arguments"):
        if key in raw_args and isinstance(raw_args[key], dict):
            return raw_args[key]

    return raw_args


def run_agent(user_query: str) -> None:
    messages = [
        SystemMessage(
            content=(
                "You are a university AI agent. "
                "Use calculator for mathematics. "
                "Use search_student_info for saved user information. "
                "For every university, degree-program, module, subject, or handbook "
                "question, you MUST use rag_search before answering."
            )
        ),
        HumanMessage(content=user_query),
    ]

    response = llm_with_tools.invoke(messages)

    print("\n[TOOL SELECTED]", response.tool_calls)
    messages.append(response)

    if not response.tool_calls:
        print("\nAgent:", response.content)
        return

    for tool_call in response.tool_calls:
        tool_args = normalize_tool_args(tool_call["args"])
        tool_result = tool_map[tool_call["name"]].invoke(tool_args)

        print("\n[TOOL RESULT]\n", tool_result)

        messages.append(
            ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"],
            )
        )

    final_response = llm.invoke(messages)
    print("\nAgent:", final_response.content)


if __name__ == "__main__":
    setup_database()

    if not HANDBOOK_FILE.exists():
        print(f"Missing handbook file: {HANDBOOK_FILE}")
        raise SystemExit(1)

    print("Building university handbook knowledge base...")
    vector_store = build_vector_store()

    print("RAG-POWERED UNIVERSITY AI AGENT")
    print("Tools: Calculator, Memory Search, RAG Search")
    print("Type 'exit' to close the program.")

    while True:
        query = input("\nYou: ")

        if query.lower() == "exit":
            break

        run_agent(query)