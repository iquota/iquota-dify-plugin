"""Minimal client for the public iQuota MCP endpoint (streamable HTTP, no authentication)."""

import json
from typing import Any

import httpx

MCP_URL = "https://iquota.io/full/mcp"
_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "iquota-dify-plugin/0.0.1",
}


def _parse(resp: httpx.Response) -> dict[str, Any]:
    resp.raise_for_status()
    if resp.headers.get("content-type", "").startswith("text/event-stream"):
        last = None
        for line in resp.text.splitlines():
            if line.startswith("data:"):
                last = json.loads(line[5:].strip())
        if last is None:
            raise RuntimeError("Empty response from iQuota")
        return last
    return resp.json()


def call_tool(name: str, arguments: dict[str, Any]) -> Any:
    """Call one iQuota tool and return its structured result (or its text)."""
    args = {k: v for k, v in arguments.items() if v not in (None, "")}
    with httpx.Client(timeout=60, headers=_HEADERS) as client:
        init = client.post(MCP_URL, json={
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                       "clientInfo": {"name": "iquota-dify-plugin", "version": "0.0.1"}},
        })
        _parse(init)
        headers = {}
        if init.headers.get("mcp-session-id"):
            headers["Mcp-Session-Id"] = init.headers["mcp-session-id"]
        client.post(MCP_URL, headers=headers,
                    json={"jsonrpc": "2.0", "method": "notifications/initialized"})
        out = _parse(client.post(MCP_URL, headers=headers, json={
            "jsonrpc": "2.0", "id": 2, "method": "tools/call",
            "params": {"name": name, "arguments": args},
        }))
    if "error" in out:
        raise RuntimeError(out["error"].get("message", "iQuota error"))
    result = out.get("result", {})
    if result.get("structuredContent") is not None:
        return result["structuredContent"]
    text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    try:
        return json.loads(text)
    except ValueError:
        return text
