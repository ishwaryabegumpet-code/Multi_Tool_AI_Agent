import ast
import operator
from pathlib import Path
from ddgs import DDGS


# TOOL 1: WEB SEARCH
def web_search(query: str) -> str:
    """Search the internet for information about a given query."""

    results = DDGS().text(
        query,
        max_results=5
    )

    output = []

    for item in results:
        output.append(
            f"Title: {item.get('title')}\n"
            f"Description: {item.get('body')}\n"
            f"URL: {item.get('href')}"
        )

    return "\n\n".join(output) if output else "No results found."


# TOOL 2: CALCULATOR
def calculator(expression: str) -> str:
    """Calculate a mathematical expression."""

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg
    }

    def calculate(node):

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value
            raise ValueError("Invalid number")

        if isinstance(node, ast.BinOp):
            op = operators.get(type(node.op))

            if op is None:
                raise ValueError("Unsupported operation")

            return op(
                calculate(node.left),
                calculate(node.right)
            )

        if isinstance(node, ast.UnaryOp):
            op = operators.get(type(node.op))

            if op is None:
                raise ValueError("Unsupported operation")

            return op(calculate(node.operand))

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")

    return str(calculate(tree.body))


# TOOL 3: FILE READER
def read_file(file_path: str) -> str:
    """Read an authorized local TXT, MD or CSV file."""

    path = Path(file_path).resolve()

    if path.suffix.lower() not in [".txt", ".md", ".csv"]:
        return "Only TXT, MD and CSV files are allowed."

    if not path.is_file():
        return "File not found."

    if path.stat().st_size > 1_000_000:
        return "File is too large."

    return path.read_text(encoding="utf-8")