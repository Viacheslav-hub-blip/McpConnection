from __future__ import annotations

from collections.abc import Callable, Mapping
from copy import deepcopy
from typing import Any

from .make_mcp_client import make_client


async def load_tools(
    server_config: Mapping[str, dict[str, Any]],
    session_getter: Callable[[], str | None] | None = None,
    user_id_getter: Callable[[], str | None] | None = None,
) -> list[Any]:
    """Load LangChain tools from one or more MCP servers."""
    effective_config = deepcopy(dict(server_config))

    if session_getter is not None and user_id_getter is not None:
        session_id = session_getter()
        user_id = user_id_getter()
        if session_id:
            for config in effective_config.values():
                headers = dict(config.get("headers", {}))
                headers["X-Session-ID"] = session_id
                headers["X-User-ID"] = user_id
                config["headers"] = headers

    client = await make_client(effective_config)
    try:
        tools = await client.get_tools()
    except Exception as exc:
        raise ConnectionError(f"Failed to load tools from the MCP service: {exc}") from exc

    for tool in tools:
        tool.handle_tool_error = True

    return tools
