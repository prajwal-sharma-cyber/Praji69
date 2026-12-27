# AI Agent — GitHub Issue Triage

## 🎬 Demo video

[![AI Agent demo — watch the video](demo/thumbnail.svg)](https://htmlpreview.github.io/?https://github.com/prajwal-sharma-cyber/Praji69/blob/main/ai-agent-github/demo/index.html)

**[▶ Watch the 32-second demo](https://htmlpreview.github.io/?https://github.com/prajwal-sharma-cyber/Praji69/blob/main/ai-agent-github/demo/index.html)** — I ask the agent intelligent questions (issue triage, SOC alert triage, MFA fatigue) and it answers live from my code. Demo page source: [`demo/index.html`](demo/index.html)

## What it does
An observe → plan → act agent that reads a GitHub issue, classifies it (bug / feature / security / docs / performance), scores severity, searches the codebase for relevant files, and outputs a suggested fix plan plus a draft reply to the reporter.

## How to access this project
```bash
git clone https://github.com/prajwal-sharma-cyber/Praji69.git
cd Praji69/ai-agent-github
```

## Requirements
- Python 3.9+ (standard library only — nothing to install, no API keys)

## Run it
```bash
python3 agent.py                                   # sample issue, works offline
python3 agent.py --repo owner/name --issue 12      # live public GitHub issue
```

## Sample output
```
# Agent report: Login crashes with exception on empty password

- Type: **bug** (scores {'bug': 7, 'feature': 0, 'security': 3, 'docs': 0, 'performance': 0})
- Severity: **high**
- Relevant files: ['./agent.py', './README.md']

## Suggested fix plan
1. Reproduce with a failing test first
2. Trace the stack to the root cause
3. Apply the smallest fix
4. Re-run the full test suite

## Draft reply to reporter
Thanks for reporting this bug. I've triaged it as high severity and started with: reproduce with a failing test first. Updates to follow.
```

## Run the tests
```bash
python3 -m pytest test_agent.py -v
```
