# AI Agent — GitHub Issue Triage
An observe → plan → act agent that reads a GitHub issue, classifies it (bug/feature/security/docs/performance), searches the codebase for relevant files, and outputs a fix plan + draft reply.
## How to access this project
```bash
python3 agent.py                                   # sample issue, offline
python3 agent.py --repo owner/name --issue 12      # live public GitHub issue
python3 -m pytest test_agent.py -v
```
