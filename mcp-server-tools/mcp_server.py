"""MCP Server from scratch: Model Context Protocol over stdio (JSON-RPC 2.0).
Implements initialize, tools/list, tools/call - the core MCP handshake any
MCP client (Claude Desktop, Cursor, etc.) uses. Tools are security-themed."""
import hashlib, json, math, re, sys

TOOLS = [
    {"name": "password_strength", "description": "Score a password's strength and entropy",
     "inputSchema": {"type": "object", "properties": {"password": {"type": "string"}}, "required": ["password"]}},
    {"name": "hash_text", "description": "Hash text with sha256/md5/sha1",
     "inputSchema": {"type": "object", "properties": {"text": {"type": "string"},
                     "algorithm": {"type": "string", "default": "sha256"}}, "required": ["text"]}},
    {"name": "extract_iocs", "description": "Extract IPs, URLs, emails and hashes from text (defanged output)",
     "inputSchema": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}},
    {"name": "triage_log_line", "description": "Classify a log line's severity",
     "inputSchema": {"type": "object", "properties": {"line": {"type": "string"}}, "required": ["line"]}},
]

def password_strength(pw):
    pool = sum([26 if re.search(r"[a-z]", pw) else 0, 26 if re.search(r"[A-Z]", pw) else 0,
                10 if re.search(r"\d", pw) else 0, 32 if re.search(r"[^A-Za-z0-9]", pw) else 0]) or 1
    entropy = len(pw) * math.log2(pool)
    label = "weak" if entropy < 40 else "fair" if entropy < 60 else "strong" if entropy < 90 else "excellent"
    return {"entropy_bits": round(entropy, 1), "strength": label, "length": len(pw)}

def extract_iocs(text):
    return {
        "ips": re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text),
        "urls": [u.replace("http", "hxxp").replace(".", "[.]") for u in re.findall(r"https?://[^\s]+", text)],
        "emails": re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text),
        "sha256": re.findall(r"\b[a-fA-F0-9]{64}\b", text),
    }

def triage(line):
    low = line.lower()
    if any(w in low for w in ["critical", "breach", "ransom", "malware detected"]): sev = "critical"
    elif any(w in low for w in ["failed login", "denied", "blocked", "error"]): sev = "high"
    elif any(w in low for w in ["warn", "retry", "unusual"]): sev = "medium"
    else: sev = "low"
    return {"severity": sev, "line": line}

def call_tool(name, args):
    if name == "password_strength": return password_strength(args["password"])
    if name == "hash_text":
        algo = args.get("algorithm", "sha256")
        return {"algorithm": algo, "digest": hashlib.new(algo, args["text"].encode()).hexdigest()}
    if name == "extract_iocs": return extract_iocs(args["text"])
    if name == "triage_log_line": return triage(args["line"])
    raise ValueError(f"unknown tool {name}")

def handle(req):
    method, rid = req.get("method"), req.get("id")
    if method == "initialize":
        result = {"protocolVersion": "2024-11-05",
                  "capabilities": {"tools": {}},
                  "serverInfo": {"name": "security-tools-mcp", "version": "1.0.0"}}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        params = req["params"]
        out = call_tool(params["name"], params.get("arguments", {}))
        result = {"content": [{"type": "text", "text": json.dumps(out)}], "isError": False}
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": rid, "result": result}

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        try:
            req = json.loads(line)
            if "id" not in req: continue  # notification, no reply
            print(json.dumps(handle(req)), flush=True)
        except Exception as e:
            print(json.dumps({"jsonrpc": "2.0", "id": None,
                              "error": {"code": -32603, "message": str(e)}}), flush=True)

if __name__ == "__main__":
    main()
