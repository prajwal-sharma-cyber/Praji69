"""AI Agent: reads a GitHub issue, classifies it, searches a codebase for
relevant files, and produces a fix plan. Observe -> Plan -> Act loop.
Works offline on sample issues, or live: --repo owner/name --issue 12
(uses the public GitHub API, no token needed for public repos)."""
import json, os, re, sys, urllib.request

KEYWORDS = {
    "bug": ["bug", "error", "crash", "fails", "broken", "exception", "traceback"],
    "feature": ["feature", "add", "support", "request", "enhancement"],
    "security": ["security", "vulnerability", "xss", "injection", "auth", "password"],
    "docs": ["docs", "documentation", "readme", "typo"],
    "performance": ["slow", "performance", "timeout", "memory"],
}
FIX_TEMPLATES = {
    "bug": ["Reproduce with a failing test first", "Trace the stack to the root cause", "Apply the smallest fix", "Re-run the full test suite"],
    "feature": ["Clarify acceptance criteria", "Design the smallest useful version", "Implement behind existing patterns", "Add tests and update README"],
    "security": ["Confirm impact and affected versions", "Patch the root cause, not the symptom", "Add a regression/security test", "Rotate any exposed secrets and disclose responsibly"],
    "docs": ["Locate the inaccurate section", "Rewrite with a working example", "Verify every command/link"],
    "performance": ["Profile before optimising", "Fix the measured hotspot", "Benchmark before/after"],
}

def classify(issue):
    text = (issue["title"] + " " + issue.get("body", "")).lower()
    scores = {k: sum(text.count(w) for w in words) for k, words in KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] else "bug", scores

def search_codebase(root, issue, limit=5):
    terms = [t for t in re.findall(r"[a-z_]{4,}", (issue["title"] + " " + issue.get("body", "")).lower())
             if t not in ("this", "that", "with", "from", "when", "error")]
    hits = []
    for dirpath, _, files in os.walk(root):
        for f in files:
            if f.endswith((".py", ".md", ".js", ".txt")):
                path = os.path.join(dirpath, f)
                try: content = open(path, errors="ignore").read().lower()
                except OSError: continue
                score = sum(content.count(t) for t in set(terms))
                if score: hits.append((score, path))
    return [p for _, p in sorted(hits, reverse=True)[:limit]]

def run_agent(issue, codebase="."):
    kind, scores = classify(issue)
    files = search_codebase(codebase, issue)
    severity = "high" if kind == "security" or "crash" in issue.get("body", "").lower() else "medium"
    plan = FIX_TEMPLATES[kind]
    report = [f"# Agent report: {issue['title']}", "",
              f"- Type: **{kind}** (scores {scores})", f"- Severity: **{severity}**",
              f"- Relevant files: {files or 'none found'}", "", "## Suggested fix plan"]
    report += [f"{i}. {step}" for i, step in enumerate(plan, 1)]
    report += ["", "## Draft reply to reporter",
               f"Thanks for reporting this {kind}. I've triaged it as {severity} severity "
               f"and started with: {plan[0].lower()}. Updates to follow."]
    return "\n".join(report)

def fetch_issue(repo, number):
    url = f"https://api.github.com/repos/{repo}/issues/{number}"
    req = urllib.request.Request(url, headers={"User-Agent": "ai-agent-github"})
    with urllib.request.urlopen(req, timeout=15) as r:
        d = json.load(r)
    return {"title": d["title"], "body": d.get("body") or ""}

SAMPLE = {"title": "Login crashes with exception on empty password",
          "body": "Bug: submitting the login form with an empty password causes a crash and traceback. Auth error handling is broken."}

if __name__ == "__main__":
    if "--repo" in sys.argv:
        repo = sys.argv[sys.argv.index("--repo") + 1]
        num = sys.argv[sys.argv.index("--issue") + 1]
        issue = fetch_issue(repo, num)
    else:
        issue = SAMPLE
    print(run_agent(issue, codebase=sys.argv[sys.argv.index("--code") + 1] if "--code" in sys.argv else "."))
