# server.py

from mcp.server.fastmcp import FastMCP
from crew import run_bug_analysis

mcp = FastMCP("bug-analyzer-tool")

@mcp.tool()
def analyze_code() -> str:
    """
    Analyze Python code in sample_code.py and suggest fixes
    """
    return run_bug_analysis()

if __name__ == "__main__":
    mcp.run(transport="stdio")
