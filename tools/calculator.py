import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def sine(x):
    return math.sin(x)

def calculate(expression: str) -> str:
    """Evaluate a full math expression like '9+0-8+8-6*9' and give the steps."""
    try:
        result = eval(expression, {"__builtins__": {}}, {
            "sin": math.sin, "cos": math.cos,
            "sqrt": math.sqrt, "pi": math.pi
        })
        return f"{expression} = {result}"
    except Exception as e:
        return f"Error evaluating '{expression}': {str(e)}"