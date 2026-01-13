from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcpdeploy")

@mcp.tool()
def sum_int(a: int, b: int) -> int:
    """ 
       Sum two integers"
    """
    return a + b
