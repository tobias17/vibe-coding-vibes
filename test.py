import urllib.request
import json

HEADERS = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}

def call_mcp(url, method, params=None, request_id=1, session_id=None):
    """Sends a JSON-RPC request to the MCP server."""
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params or {},
        "id": request_id
    }

    data = json.dumps(payload).encode("utf-8")
    headers = dict(HEADERS)
    if session_id:
        headers["Mcp-Session-Id"] = session_id

    req = urllib.request.Request(url, data=data, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req) as response:
            session_id_out = response.headers.get("Mcp-Session-Id")
            res_body = response.read().decode("utf-8")
            # SSE responses look like: "event: message\r\ndata: {...}\r\n\r\n"
            for line in res_body.splitlines():
                if line.startswith("data:"):
                    res_body = line[len("data:"):].strip()
                    break
            return json.loads(res_body), session_id_out
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")
        return json.loads(e.read().decode("utf-8")), None

def run_test():
    server_url = "http://localhost:8000/mcp"

    print("--- 1. Initializing session ---")
    init_result, session_id = call_mcp(server_url, "initialize", params={
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test-client", "version": "0.1"}
    })
    print(f"Session ID: {session_id}")
    print(json.dumps(init_result, indent=2))

    if not session_id:
        print("Failed to get session ID, aborting.")
        return

    print(f"\n--- 2. Listing tools ---")
    tools_list, _ = call_mcp(server_url, "tools/list", session_id=session_id, request_id=2)
    print(json.dumps(tools_list, indent=2))

    if "result" in tools_list and tools_list["result"].get("tools"):
        first_tool = tools_list["result"]["tools"][0]["name"]
        print(f"\n--- 3. Calling '{first_tool}' ---")
        tool_call, _ = call_mcp(server_url, "tools/call", params={
            "name": first_tool,
            "arguments": {"code": 's("bd hh sd hh")'}
        }, session_id=session_id, request_id=3)
        print(json.dumps(tool_call, indent=2))
    else:
        print("\nNo tools found on the server.")

if __name__ == "__main__":
    run_test()
