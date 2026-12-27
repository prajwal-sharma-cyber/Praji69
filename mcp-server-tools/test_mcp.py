import json, subprocess, sys
from mcp_server import handle, password_strength, extract_iocs

def test_initialize():
    r = handle({"jsonrpc":"2.0","id":1,"method":"initialize"})
    assert r["result"]["serverInfo"]["name"] == "security-tools-mcp"
def test_tools_list():
    r = handle({"jsonrpc":"2.0","id":2,"method":"tools/list"})
    assert len(r["result"]["tools"]) == 4
def test_tools_call():
    r = handle({"jsonrpc":"2.0","id":3,"method":"tools/call",
                "params":{"name":"hash_text","arguments":{"text":"abc"}}})
    assert "ba7816bf" in r["result"]["content"][0]["text"]
def test_password_and_iocs():
    assert password_strength("correct horse battery staple!9")["entropy_bits"] > 60
    assert extract_iocs("from 1.2.3.4 see http://evil.com/x")["ips"] == ["1.2.3.4"]
def test_stdio_end_to_end():
    inp = json.dumps({"jsonrpc":"2.0","id":1,"method":"tools/list"}) + "\n"
    out = subprocess.run([sys.executable, "mcp_server.py"], input=inp,
                         capture_output=True, text=True, timeout=10)
    assert "password_strength" in out.stdout
