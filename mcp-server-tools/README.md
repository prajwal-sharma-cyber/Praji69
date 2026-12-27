# MCP Server — Security Tools

## What it does
A Model Context Protocol (MCP) server built **from scratch** (JSON-RPC 2.0 over stdio): implements `initialize`, `tools/list`, and `tools/call`. It exposes 4 security tools an AI client can call:
- `password_strength` — score a password's strength and entropy
- `hash_text` — hash text with sha256 / md5 / sha1
- `extract_iocs` — extract IPs, URLs, emails and hashes from text (defanged output)
- `triage_log_line` — classify a log line's severity

Compatible with MCP clients like Claude Desktop and Cursor.

## How to access this project
```bash
git clone https://github.com/prajwal-sharma-cyber/Praji69.git
cd Praji69/mcp-server-tools
```

## Requirements
- Python 3.9+ (standard library only — nothing to install, no API keys)

## Try it from the terminal
```bash
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 mcp_server.py
```

## Sample output
```json
{"jsonrpc": "2.0", "id": 1, "result": {"tools": [{"name": "password_strength", "description": "Score a password's strength and entropy", ...}, {"name": "hash_text", ...}, {"name": "extract_iocs", ...}, {"name": "triage_log_line", ...}]}}
```

## Connect an MCP client
Add this server to your client's MCP config with command `python3` and args `["/path/to/mcp-server-tools/mcp_server.py"]`, then restart the client — the 4 tools will appear for the model to call.

## Run the tests
```bash
python3 -m pytest test_mcp.py -v
```


## Demo video

▶️ [Watch the MCP Server demo](demo/index.html) — 32s vertical demo with real run output (download/open the HTML player, or view the MP4 in your_files copy).
