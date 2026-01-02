from langchain.tools import tool

@tool
def calculator(a: float, b: float) -> float:
    """Perform arithmetic calculations"""
    return a + b

