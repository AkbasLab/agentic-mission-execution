"""The small part of the Model Context Protocol the map track needs: tools, listed and called (NAV-04 arm C, 2026-12-07).

    server = McpServer("auv-lookups", "1", tools)          # tools: name -> Tool(description, input_schema, handler)
    client = McpClient(LocalTransport(server))             # or StdioTransport(a server process)
    client.initialize()
    client.list_tools()                                    # [{"name", "description", "inputSchema"}, ...]
    client.call_tool("route_to", {"target": "P12"})        # {"content": [{"type": "text", "text": ...}], "isError": False}

WHAT IT IS. MCP (Anthropic, 2024) connects a model's host program to servers that offer tools; its messages are JSON-RPC
2.0. This is written from the specification, version 2025-11-25 [1], clean-room (no third-party agent code, the
project's rule; the official SDK would also be a download):

    initialize               the client says its protocolVersion and capabilities; the server answers with the version
                             it speaks, its capabilities ({"tools": {"listChanged": false}}) and serverInfo; then the
                             client sends the notification notifications/initialized
    tools/list               {"tools": [{"name", "description", "inputSchema"}]}  (no pagination: a few tools)
    tools/call               {"name", "arguments"} -> {"content": [{"type": "text", "text"}], "isError": bool}; an
                             unknown tool is a JSON-RPC error (-32602), a tool that fails is a result with isError
    ping                     -> {}

    Request ids are strings or integers, never null. Over stdio each message is one line of UTF-8 JSON with no newline
    inside it; nothing else goes to stdout.

Version 2026-07-28 replaces the initialize handshake (a server/discover call, the version in every request's _meta) [1];
this speaks 2025-11-25 only, and says so to a client asking for another.

WHY. Arm C asks whether the model, told it may look things up, KNOWS WHAT TO ASK when a found truck's spot is shown
blocked (NAV-04). The look-ups are served the standard way so that the same server can later serve any MCP host.

[1] https://modelcontextprotocol.io/specification/2025-11-25 (basic/lifecycle, basic/transports, server/tools,
    basic/utilities/ping), read 2026-12-07; https://modelcontextprotocol.io/specification/versioning
"""

from __future__ import annotations

import json
import threading
from dataclasses import dataclass
from typing import Any, Callable

__all__ = ["PROTOCOL_VERSION", "Tool", "McpServer", "McpClient", "McpError", "LocalTransport", "StdioTransport",
           "serve_stdio"]

PROTOCOL_VERSION = "2025-11-25"
PARSE_ERROR, INVALID_REQUEST, METHOD_NOT_FOUND, INVALID_PARAMS, INTERNAL_ERROR = -32700, -32600, -32601, -32602, -32603


@dataclass(frozen=True)
class Tool:
    description: str
    input_schema: dict[str, Any]
    handler: Callable[[dict[str, Any]], Any]     # arguments -> anything JSON can carry; raises ValueError on bad input


class McpError(Exception):
    def __init__(self, code: int, message: str, data: Any = None) -> None:
        super().__init__(f"{message} ({code})")
        self.code, self.message, self.data = code, message, data


def _error(rid: Any, code: int, message: str, data: Any = None) -> dict[str, Any]:
    err: dict[str, Any] = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    return {"jsonrpc": "2.0", "id": rid, "error": err}


class McpServer:
    """Answers one JSON-RPC message at a time (`handle_line`): the tools it was given, listed and called."""

    def __init__(self, name: str, version: str, tools: dict[str, Tool]) -> None:
        self.name, self.version, self.tools = name, version, dict(tools)
        self.initialized = False

    def handle_line(self, line: str) -> str | None:
        try:
            message = json.loads(line)
        except ValueError as exc:
            return json.dumps(_error(None, PARSE_ERROR, f"not JSON: {exc}"))
        reply = self.handle(message)
        return None if reply is None else json.dumps(reply, separators=(",", ":"))

    def handle(self, message: Any) -> dict[str, Any] | None:
        if not isinstance(message, dict) or message.get("jsonrpc") != "2.0" or not isinstance(message.get("method"), str):
            return _error(message.get("id") if isinstance(message, dict) else None, INVALID_REQUEST,
                          "not a JSON-RPC 2.0 request")
        method, params = message["method"], message.get("params") or {}
        if "id" not in message:                                     # a notification: nothing is answered
            if method == "notifications/initialized":
                self.initialized = True
            return None
        rid = message["id"]
        if rid is None or isinstance(rid, bool) or not isinstance(rid, (str, int)):
            return _error(None, INVALID_REQUEST, "a request id is a string or an integer, never null")
        if not isinstance(params, dict):
            return _error(rid, INVALID_PARAMS, "params is an object")
        if method == "initialize":
            return {"jsonrpc": "2.0", "id": rid, "result": {
                "protocolVersion": PROTOCOL_VERSION,                # the one version spoken, whatever was asked
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": self.name, "version": self.version}}}
        if method == "ping":
            return {"jsonrpc": "2.0", "id": rid, "result": {}}
        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": rid, "result": {"tools": [
                {"name": n, "description": t.description, "inputSchema": t.input_schema}
                for n, t in self.tools.items()]}}
        if method == "tools/call":
            name, arguments = params.get("name"), params.get("arguments") or {}
            if name not in self.tools:
                return _error(rid, INVALID_PARAMS, f"Unknown tool: {name}")
            if not isinstance(arguments, dict):
                return _error(rid, INVALID_PARAMS, "arguments is an object")
            try:
                out = self.tools[name].handler(arguments)
                text, failed = (out if isinstance(out, str) else json.dumps(out, separators=(",", ":"))), False
            except ValueError as exc:                               # a tool error: told to the model, which may retry
                text, failed = str(exc), True
            except Exception as exc:  # noqa: BLE001 -- the server answers; the caller records it
                return _error(rid, INTERNAL_ERROR, f"{name} failed: {exc!r}")
            return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": text}],
                                                            "isError": failed}}
        return _error(rid, METHOD_NOT_FOUND, f"Method not found: {method}")


class LocalTransport:
    """The server in this process: each message goes over as the line stdio would carry, and back."""

    def __init__(self, server: McpServer) -> None:
        self.server = server

    def send(self, line: str) -> str | None:
        if "\n" in line:
            raise ValueError("an MCP message over stdio has no newline inside it")
        return self.server.handle_line(line)


class StdioTransport:
    """A server process's stdin and stdout (text streams): one line out, and for a request one line back."""

    def __init__(self, stdin: Any, stdout: Any) -> None:
        self.stdin, self.stdout, self.lock = stdin, stdout, threading.Lock()

    def send(self, line: str) -> str | None:
        if "\n" in line:
            raise ValueError("an MCP message over stdio has no newline inside it")
        with self.lock:
            self.stdin.write(line + "\n")
            self.stdin.flush()
            if '"id"' not in line:                                  # a notification: no answer comes
                return None
            return self.stdout.readline().rstrip("\n")


def serve_stdio(server: McpServer, stdin: Any, stdout: Any) -> None:
    """Serve over a pair of text streams until stdin ends: one message per line, one answer per request."""
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        reply = server.handle_line(line)
        if reply is not None:
            stdout.write(reply + "\n")
            stdout.flush()


class McpClient:
    def __init__(self, transport: Any, name: str = "auv-drone", version: str = "1") -> None:
        self.transport, self.name, self.version = transport, name, version
        self._next = 0
        self.server_info: dict[str, Any] | None = None

    def _request(self, method: str, params: dict[str, Any] | None = None) -> Any:
        self._next += 1
        message: dict[str, Any] = {"jsonrpc": "2.0", "id": self._next, "method": method}
        if params is not None:
            message["params"] = params
        line = self.transport.send(json.dumps(message, separators=(",", ":")))
        reply = json.loads(line)
        if reply.get("id") != self._next:
            raise McpError(INVALID_REQUEST, f"answer to request {reply.get('id')!r}, not {self._next}")
        if "error" in reply:
            e = reply["error"]
            raise McpError(e.get("code", INTERNAL_ERROR), e.get("message", ""), e.get("data"))
        return reply["result"]

    def initialize(self) -> dict[str, Any]:
        result = self._request("initialize", {"protocolVersion": PROTOCOL_VERSION, "capabilities": {},
                                              "clientInfo": {"name": self.name, "version": self.version}})
        if result.get("protocolVersion") != PROTOCOL_VERSION:
            raise McpError(INVALID_PARAMS, f"the server speaks {result.get('protocolVersion')!r}, "
                                           f"not {PROTOCOL_VERSION}")
        if "tools" not in result.get("capabilities", {}):
            raise McpError(INVALID_PARAMS, "the server offers no tools")
        self.transport.send(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}))
        self.server_info = result.get("serverInfo")
        return result

    def list_tools(self) -> list[dict[str, Any]]:
        return list(self._request("tools/list", {})["tools"])

    def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        return self._request("tools/call", {"name": name, "arguments": arguments})

    def ping(self) -> None:
        self._request("ping")
