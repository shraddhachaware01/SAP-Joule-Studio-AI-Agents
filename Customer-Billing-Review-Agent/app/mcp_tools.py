"""Shim module exposing MCP tool helpers at the top-level app package.

Re-exports ``get_mcp_tools`` from the AGW provider so callers can do::

    import mcp_tools
    tools = await mcp_tools.get_mcp_tools()

instead of importing directly from ``mcp_providers.agw``.
"""
from mcp_providers.agw import get_mcp_tools  # noqa: F401 — re-export

__all__ = ["get_mcp_tools"]
