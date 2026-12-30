import logging

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("FirstMCP")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtracts two numbers."""
    return a - b

@mcp.tool()
def division(a: float, b: float) -> float:
    """divide two numbers."""
    try:
        return a / b
    except ZeroDivisionError :
        raise ValueError("b should be greater the zero")
    finally:
        logging.info("completed")
        

if __name__ == "__main__":
    mcp.run(transport="stdio")
