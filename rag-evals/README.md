# RAG Evals — 50-Question Benchmark
Evaluation harness for the RAG-from-scratch system: 50 questions across 10 cybersecurity docs, scoring retrieval hit@1, hit@3 and answer keyword accuracy, with a failure report.
## How to access this project
```bash
python3 run_evals.py     # prints scores, writes EVAL_REPORT.md + eval_report.json
python3 -m pytest test_evals.py -v
```
