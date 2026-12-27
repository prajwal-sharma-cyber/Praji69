# RAG Eval Report (50 questions)

- Retrieval hit@1: **86%** (43/50)
- Retrieval hit@3: **98%** (49/50)
- Answer keyword accuracy: **98%** (49/50)

## Failures (hit@1 miss)
- What should analysts do with true positives? -> got ['siem', 'soc-triage', 'iam'], expected soc-triage
- What does containment do? -> got ['iam', 'incident-response'], expected incident-response
- What comes after eradicate? -> got ['iam', 'incident-response'], expected incident-response
- What is the final IR phase? -> got ['iam'], expected incident-response
- Prioritisation uses severity and what? -> got ['iam', 'soc-triage', 'vuln-management'], expected vuln-management
- What does vuln management track? -> got ['iam', 'grc', 'vuln-management'], expected vuln-management
- What does GRC align security with? -> got ['phishing', 'iam', 'grc'], expected grc
