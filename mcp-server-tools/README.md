# MCP Server — Security Tools
A Model Context Protocol server built from scratch (JSON-RPC 2.0 over stdio): `initialize`, `tools/list`, `tools/call`. Tools: password_strength, hash_text, extract_iocs, triage_log_line. Compatible with MCP clients like Claude Desktop / Cursor.
## How to access this project
```bash
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 mcp_server.py
python3 -m pytest test_mcp.py -v
```
Add to an MCP client config as command `python3`, args `["mcp_server.py"]`.
