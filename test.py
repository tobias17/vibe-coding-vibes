import urllib.request
import json
import argparse
from dataclasses import dataclass

# ============================================================
#  CORE LIB
# ============================================================

HEADERS = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}

def _call_mcp(url, method, params=None, request_id=1, session_id=None):
    payload = {"jsonrpc": "2.0", "method": method, "params": params or {}, "id": request_id}
    data = json.dumps(payload).encode("utf-8")
    headers = dict(HEADERS)
    if session_id:
        headers["Mcp-Session-Id"] = session_id

    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as response:
            session_id_out = response.headers.get("Mcp-Session-Id")
            res_body = response.read().decode("utf-8")
            for line in res_body.splitlines():
                if line.startswith("data:"):
                    res_body = line[len("data:"):].strip()
                    break
            return json.loads(res_body), session_id_out
    except urllib.error.HTTPError as e:
        return json.loads(e.read().decode("utf-8")), None


@dataclass
class McpCall:
    name: str
    args: dict


def test_mcp(endpoint, calls):
    parser = argparse.ArgumentParser(description="Run MCP tool tests.")
    parser.add_argument("case", nargs="?", choices=list(calls.keys()), help="Test case to run (runs all if omitted)")
    parsed = parser.parse_args()

    selected = {parsed.case: calls[parsed.case]} if parsed.case else calls

    result, session_id = _call_mcp(endpoint, "initialize", params={
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test-client", "version": "0.1"}
    })
    if not session_id:
        print("Failed to initialize session.")
        return

    passed = failed = 0
    for case_name, call in selected.items():
        response, _ = _call_mcp(endpoint, "tools/call", params={
            "name": call.name,
            "arguments": call.args
        }, session_id=session_id, request_id=2)

        if "error" in response:
            print(f"[FAIL] {case_name}: {response['error']}")
            failed += 1
        else:
            content = response.get("result", {}).get("content", [{}])
            text = content[0].get("text", "") if content else ""
            print(f"[PASS] {case_name}: {text}")
            passed += 1

    print(f"\n{passed} passed, {failed} failed.")


# ============================================================
#  STRUDEL TEST IMPL
# ============================================================

if __name__ == "__main__":
    test_mcp(
        endpoint="http://localhost:8000/mcp",
        calls={
            "basic_play_strudel": McpCall(
                name="play_strudel",
                args={"code": 's("bd hh sd hh")'},
            ),
            "more_notes": McpCall(
                name="play_strudel",
                args={"code": 's("bd hh sd hh bd hh sd hh bd hh sd hh bd hh sd hh")'},
            ),
        }
    )
