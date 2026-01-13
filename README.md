```markdown
#  MCP Server — Simple Deployment Example

A minimal, package-ready MCP server that adds two integers — ready to deploy and run anywhere.

---

## Quick Start
## Connect an MCP Client - eg : Claude
{
  "mcpServers": {
    "add_num": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/sumitKash/mcp-sever-package-deployment.git,
        "mcp-server"
      ]
    }
  }
}

> Requires [`uv`] and mcp[cli]
---

##  Project Structure
```
src/
 └─ mcp_server/
     ├─ __init__.py
     ├─ __main__.py      # Entry point
     └─ deployment.py    # Server logic (adds two ints)
pyproject.toml          # Package config & scripts
```

---

