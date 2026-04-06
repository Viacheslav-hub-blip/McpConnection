from __future__ import annotations

from typing import Any

from langchain_mcp_adapters.client import MultiServerMCPClient


async def make_client(server_config: dict[str, dict[str, Any]]) -> MultiServerMCPClient:
    return MultiServerMCPClient(server_config)
