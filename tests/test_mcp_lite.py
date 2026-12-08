"""The Model Context Protocol, the small part the map track speaks (agentic_nav/mcp_lite.py, NAV-04 arm C, 2026-12-07).

    python -m unittest tests.test_mcp_lite

What the specification (2025-11-25) asks of a server and a client that list and call tools: the handshake, the tools'
list and calls, the two kinds of failure (a JSON-RPC error; a tool's own error as a result), ids, ping, and stdio's
framing -- in this process and across a real pipe to another process.
"""

from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from agentic_nav.lookups import LOOKUP_TOOLS, _target, ollama_tools  # noqa: E402
from agentic_nav.mcp_lite import (PROTOCOL_VERSION, LocalTransport, McpClient, McpError, McpServer,  # noqa: E402
                                  StdioTransport, Tool, serve_stdio)


def _add(args):
    if not isinstance(args.get("a"), (int, float)):
        raise ValueError("a is a number")
    return {"sum": args["a"] + args.get("b", 0)}


def server():
    return McpServer("test", "1", {"add": Tool("Adds a and b.", {"type": "object", "properties": {
        "a": {"type": "number"}, "b": {"type": "number"}}, "required": ["a"]}, _add)})


class ServerTests(unittest.TestCase):
    def ask(self, s, message):
        reply = s.handle_line(json.dumps(message))
        return None if reply is None else json.loads(reply)

    def test_the_handshake(self):
        s = server()
        r = self.ask(s, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": PROTOCOL_VERSION, "capabilities": {}, "clientInfo": {"name": "t", "version": "1"}}})
        self.assertEqual(r["id"], 1)
        self.assertEqual(r["result"]["protocolVersion"], "2025-11-25")
        self.assertEqual(r["result"]["capabilities"], {"tools": {"listChanged": False}})
        self.assertEqual(r["result"]["serverInfo"], {"name": "test", "version": "1"})
        self.assertFalse(s.initialized)
        self.assertIsNone(self.ask(s, {"jsonrpc": "2.0", "method": "notifications/initialized"}))   # no answer
        self.assertTrue(s.initialized)
        other = self.ask(s, {"jsonrpc": "2.0", "id": 2, "method": "initialize", "params": {
            "protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "t", "version": "1"}}})
        self.assertEqual(other["result"]["protocolVersion"], "2025-11-25")       # the one it speaks

    def test_tools_are_listed_and_called(self):
        s = server()
        listed = self.ask(s, {"jsonrpc": "2.0", "id": "a", "method": "tools/list"})["result"]["tools"]
        self.assertEqual(listed, [{"name": "add", "description": "Adds a and b.", "inputSchema": {
            "type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}}, "required": ["a"]}}])
        r = self.ask(s, {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "add",
                                                                                      "arguments": {"a": 2, "b": 3}}})
        self.assertEqual(r["result"], {"content": [{"type": "text", "text": '{"sum":5}'}], "isError": False})

    def test_two_kinds_of_failure(self):
        s = server()
        unknown = self.ask(s, {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "fly"}})
        self.assertEqual(unknown["error"]["code"], -32602)                       # a protocol error
        self.assertIn("Unknown tool: fly", unknown["error"]["message"])
        bad = self.ask(s, {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "add",
                                                                                        "arguments": {"a": "x"}}})
        self.assertTrue(bad["result"]["isError"])                                # the tool's own: the model reads it
        self.assertEqual(bad["result"]["content"][0]["text"], "a is a number")
        self.assertEqual(self.ask(s, {"jsonrpc": "2.0", "id": 5, "method": "resources/list"})["error"]["code"], -32601)
        self.assertEqual(json.loads(s.handle_line("{not json"))["error"]["code"], -32700)

    def test_ids_are_strings_or_integers_never_null(self):
        s = server()
        for rid in (None, 1.5, True, [1]):
            with self.subTest(rid=rid):
                r = self.ask(s, {"jsonrpc": "2.0", "id": rid, "method": "ping"})
                self.assertEqual(r["error"]["code"], -32600)
        self.assertEqual(self.ask(s, {"jsonrpc": "2.0", "id": "p", "method": "ping"}), {"jsonrpc": "2.0", "id": "p",
                                                                                         "result": {}})


class ClientTests(unittest.TestCase):
    def test_client_and_server_in_one_process(self):
        c = McpClient(LocalTransport(server()))
        self.assertEqual(c.initialize()["protocolVersion"], PROTOCOL_VERSION)
        self.assertTrue(c.transport.server.initialized)
        self.assertEqual([t["name"] for t in c.list_tools()], ["add"])
        self.assertEqual(json.loads(c.call_tool("add", {"a": 1})["content"][0]["text"]), {"sum": 1})
        with self.assertRaises(McpError) as caught:
            c.call_tool("nothing", {})
        self.assertEqual(caught.exception.code, -32602)
        c.ping()

    def test_stdio_framing_one_line_each(self):
        lines = [json.dumps({"jsonrpc": "2.0", "id": 1, "method": "ping"}),
                 json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}),
                 json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                             "params": {"name": "add", "arguments": {"a": 1, "b": 1}}}), ""]
        out = io.StringIO()
        serve_stdio(server(), io.StringIO("\n".join(lines)), out)
        answers = out.getvalue().splitlines()
        self.assertEqual(len(answers), 2)                                    # none for the notification
        self.assertEqual([json.loads(a)["id"] for a in answers], [1, 2])
        with self.assertRaises(ValueError):
            LocalTransport(server()).send('{"jsonrpc": "2.0",\n"id": 1, "method": "ping"}')

    def test_across_a_pipe_to_another_process(self):
        code = ("import sys; sys.path.insert(0, %r)\n"
                "from tests.test_mcp_lite import server\n"
                "from agentic_nav.mcp_lite import serve_stdio\n"
                "serve_stdio(server(), sys.stdin, sys.stdout)\n") % ROOT
        p = subprocess.Popen([sys.executable, "-c", code], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             text=True, encoding="utf-8", cwd=ROOT)
        try:
            c = McpClient(StdioTransport(p.stdin, p.stdout))
            c.initialize()
            self.assertEqual([t["name"] for t in c.list_tools()], ["add"])
            self.assertEqual(json.loads(c.call_tool("add", {"a": 20, "b": 22})["content"][0]["text"]), {"sum": 42})
        finally:
            p.stdin.close()
            p.wait(timeout=30)
            p.stdout.close()
        self.assertEqual(p.returncode, 0)


class LookupToolTests(unittest.TestCase):
    def test_the_two_look_ups_and_their_ollama_form(self):
        self.assertEqual(sorted(LOOKUP_TOOLS), ["points_within_sight", "route_to"])
        listed = [{"name": n, "description": d, "inputSchema": s} for n, (d, s) in LOOKUP_TOOLS.items()]
        tools = ollama_tools(listed)
        self.assertEqual([t["function"]["name"] for t in tools], ["points_within_sight", "route_to"])
        self.assertTrue(all(t["type"] == "function" and t["function"]["parameters"]["type"] == "object" for t in tools))

    def test_an_ollama_round_offers_tools_without_a_schema_and_reads_the_calls(self):
        from agentic_nav.nav_ask import NavOllamaAsk
        sent = []

        class Client:
            def chat(self, **kw):
                sent.append(kw)
                if kw.get("tools"):
                    return {"message": {"role": "assistant", "content": "", "tool_calls": [
                        {"function": {"name": "route_to", "arguments": {"target": [1, 2]}}}]},
                        "prompt_eval_count": 100, "eval_count": 7}
                return {"message": {"role": "assistant", "content": '{"selected_tool": "hold"}'},
                        "prompt_eval_count": 120, "eval_count": 9}
        config = type("C", (), {"model": "llama3.3:70b", "options": {"temperature": 0}, "timeout_s": 60})()
        ask = NavOllamaAsk(config, "http://x", client=Client())
        tools = ollama_tools([{"name": n, "description": d, "inputSchema": s} for n, (d, s) in LOOKUP_TOOLS.items()])
        out = ask.chat_round({"messages": [{"role": "user", "content": "go"}], "tools": tools, "schema": None})
        self.assertEqual(out["tool_calls"], [{"name": "route_to", "arguments": {"target": [1, 2]}}])
        self.assertEqual(out["tokens"], 107)
        self.assertEqual(out["assistant"]["tool_calls"][0]["function"]["name"], "route_to")
        self.assertIn("tools", sent[0])
        self.assertNotIn("format", sent[0])                          # a schema would forbid the call
        last = ask.chat_round({"messages": [], "tools": None, "schema": {"type": "object"}})
        self.assertEqual((last["tool_calls"], last["content"]), ([], '{"selected_tool": "hold"}'))
        self.assertNotIn("tools", sent[1])
        self.assertEqual(sent[1]["format"], {"type": "object"})
        self.assertEqual(ask.calls, 2)

    def test_a_target_is_an_id_or_a_point_also_as_text(self):
        self.assertEqual(_target("P12"), "P12")
        self.assertEqual(_target("Drone2"), "Drone2")
        self.assertEqual(_target([3, 4.5]), [3.0, 4.5])
        self.assertEqual(_target("[3, -4]"), [3.0, -4.0])
        self.assertEqual(_target("3.5, -4"), [3.5, -4.0])
        for bad in (None, [1], [1, "a"], "[1, 2", [float("nan"), 1], True):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                _target(bad)


if __name__ == "__main__":
    unittest.main()
