# mcpconnection

Small helper package for working with MCP servers through `langchain-mcp-adapters`.

The package exposes two public functions:

- `make_client(server_config)` creates `MultiServerMCPClient`
- `load_tools(server_config, session_getter=None, user_id_getter=None)` loads LangChain tools from configured MCP servers

The distribution name is `mcpconnection`, and the Python import path is `mcp_connection`.

## Installation

Install from a local path:

```bash
pip install ../McpConnection
```

With `uv`:

```bash
uv add ../McpConnection
```

If you want to keep it as a path dependency in another `pyproject.toml`:

```toml
[project]
dependencies = [
    "mcpconnection",
]

[tool.uv.sources]
mcpconnection = { path = "../McpConnection" }
```

## Usage

```python
from mcp_connection import load_tools, make_client

server_config = {
    "my_server": {
        "transport": "streamable_http",
        "url": "http://localhost:8000/mcp",
        "headers": {
            "Authorization": "Bearer <token>",
        },
    }
}

client = await make_client(server_config)
tools = await load_tools(server_config)
```

## Session Headers

`load_tools(...)` can optionally add request headers to every configured server:

```python
tools = await load_tools(
    server_config,
    session_getter=lambda: "session-123",
    user_id_getter=lambda: "user-42",
)
```

When `session_getter()` returns a value, the package adds:

- `X-Session-ID`
- `X-User-ID`

The input config is copied before modification, so the original dictionary is not mutated.

## Expected `server_config` shape

The package forwards `server_config` directly to `langchain_mcp_adapters.client.MultiServerMCPClient`, so each server entry should match the configuration format supported by `langchain-mcp-adapters`.

Typical fields are:

- `transport`
- `url`
- `headers`

## Development Check

To verify local imports:

```bash
python -c "from mcp_connection import load_tools, make_client; print(load_tools, make_client)"
```
